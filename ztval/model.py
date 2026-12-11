"""Load and resolve the inventory, documented flow list, and rule set.

All three inputs are TOML files (Python 3.11+ reads TOML with the standard
library, so the tool has no third-party dependencies).

Selectors used in flows and rules may name:
  * an asset id        -> that asset only
  * a zone id          -> every asset in that zone
  * "any"              -> every asset in the inventory
Services may name a service id from the inventory or "any".
"""

from __future__ import annotations

import ipaddress
import tomllib
from dataclasses import dataclass, field
from pathlib import Path

ANY = "any"


class ModelError(ValueError):
    """Raised when an input file is malformed or references unknown names."""


@dataclass(frozen=True)
class Zone:
    id: str
    name: str
    cidrs: tuple
    esp: bool = False
    impact: str = "none"          # high | medium | low | none
    kind: str = "general"         # general | eacms | pacs | monitoring | external


@dataclass(frozen=True)
class Asset:
    id: str
    zone: str
    ip: str
    role: str = ""


@dataclass(frozen=True)
class Service:
    id: str
    protocol: str                 # tcp | udp | icmp
    port: int | None
    interactive: bool = False     # interactive remote access (e.g. SSH, RDP)
    industrial: bool = False      # control-system protocol (e.g. DNP3, IEC 61850 MMS)


@dataclass(frozen=True)
class Flow:
    id: str
    source: str
    destination: str
    service: str
    disposition: str              # required | prohibited
    owner: str = ""
    justification: str = ""


@dataclass
class Rule:
    id: str
    source: str
    destination: str
    service: str
    action: str                   # allow | deny
    owner: str = ""
    justification: str = ""
    review_date: str = ""
    expires: str = ""
    log: bool = True
    position: int = 0


@dataclass
class Inventory:
    name: str
    zones: dict = field(default_factory=dict)
    assets: dict = field(default_factory=dict)
    services: dict = field(default_factory=dict)

    # ---- selector resolution -------------------------------------------
    def resolve_assets(self, selector: str) -> frozenset:
        if selector == ANY:
            return frozenset(self.assets)
        if selector in self.assets:
            return frozenset([selector])
        if selector in self.zones:
            return frozenset(a.id for a in self.assets.values() if a.zone == selector)
        raise ModelError(f"unknown asset or zone '{selector}'")

    def resolve_services(self, selector: str) -> frozenset:
        if selector == ANY:
            return frozenset(self.services)
        if selector in self.services:
            return frozenset([selector])
        raise ModelError(f"unknown service '{selector}'")

    def zone_of(self, asset_id: str) -> Zone:
        return self.zones[self.assets[asset_id].zone]

    # ---- lookups used by the monitor ------------------------------------
    def asset_by_ip(self, ip: str):
        for asset in self.assets.values():
            if asset.ip == ip:
                return asset
        return None

    def zone_for_ip(self, ip: str):
        addr = ipaddress.ip_address(ip)
        for zone in self.zones.values():
            for cidr in zone.cidrs:
                if addr in ipaddress.ip_network(cidr):
                    return zone
        return None

    def service_for(self, protocol: str, port: int | None):
        for svc in self.services.values():
            if svc.protocol == protocol and (svc.port is None or svc.port == port):
                return svc
        return None


def _read(path: str | Path) -> dict:
    try:
        with open(path, "rb") as handle:
            return tomllib.load(handle)
    except FileNotFoundError as exc:
        raise ModelError(f"file not found: {path}") from exc
    except tomllib.TOMLDecodeError as exc:
        raise ModelError(f"{path}: {exc}") from exc


def _require(entry: dict, keys: tuple, where: str) -> None:
    missing = [k for k in keys if k not in entry]
    if missing:
        raise ModelError(f"{where}: missing field(s) {', '.join(missing)}")


def load_inventory(path: str | Path) -> Inventory:
    data = _read(path)
    inv = Inventory(name=data.get("meta", {}).get("name", str(path)))
    for z in data.get("zone", []):
        _require(z, ("id", "name"), "zone")
        inv.zones[z["id"]] = Zone(
            id=z["id"], name=z["name"], cidrs=tuple(z.get("cidrs", [])),
            esp=bool(z.get("esp", False)), impact=z.get("impact", "none"),
            kind=z.get("kind", "general"),
        )
    for a in data.get("asset", []):
        _require(a, ("id", "zone", "ip"), "asset")
        if a["zone"] not in inv.zones:
            raise ModelError(f"asset {a['id']}: unknown zone '{a['zone']}'")
        if a["id"] in inv.zones:
            raise ModelError(f"asset id '{a['id']}' collides with a zone id")
        inv.assets[a["id"]] = Asset(a["id"], a["zone"], a["ip"], a.get("role", ""))
    for s in data.get("service", []):
        _require(s, ("id", "protocol"), "service")
        inv.services[s["id"]] = Service(
            id=s["id"], protocol=s["protocol"].lower(), port=s.get("port"),
            interactive=bool(s.get("interactive", False)),
            industrial=bool(s.get("industrial", False)),
        )
    if not inv.assets:
        raise ModelError(f"{path}: inventory has no assets")
    return inv


def load_flows(path: str | Path, inv: Inventory) -> list:
    flows = []
    for f in _read(path).get("flow", []):
        _require(f, ("id", "source", "destination", "service", "disposition"), "flow")
        if f["disposition"] not in ("required", "prohibited"):
            raise ModelError(f"flow {f['id']}: disposition must be 'required' or 'prohibited'")
        for sel in (f["source"], f["destination"]):
            inv.resolve_assets(sel)
        inv.resolve_services(f["service"])
        flows.append(Flow(f["id"], f["source"], f["destination"], f["service"],
                          f["disposition"], f.get("owner", ""), f.get("justification", "")))
    return flows


def load_rules(path: str | Path) -> tuple:
    """Return (default_action, [Rule, ...]) in evaluation order."""
    data = _read(path)
    default_action = data.get("policy", {}).get("default_action", "")
    rules = []
    for pos, r in enumerate(data.get("rule", []), start=1):
        _require(r, ("id", "source", "destination", "service", "action"), "rule")
        if r["action"] not in ("allow", "deny"):
            raise ModelError(f"rule {r['id']}: action must be 'allow' or 'deny'")
        rules.append(Rule(
            id=r["id"], source=r["source"], destination=r["destination"],
            service=r["service"], action=r["action"], owner=r.get("owner", ""),
            justification=r.get("justification", ""),
            review_date=str(r.get("review_date", "")), expires=str(r.get("expires", "")),
            log=bool(r.get("log", True)), position=pos,
        ))
    return default_action, rules
