"""Deterministic baseline-deviation check for internal network security monitoring.

Compares observed connections (for example, exported from a flow collector or
network sensor inside an Electronic Security Perimeter) with the inventory and
the documented flow list. No statistical or machine-learning model is used:
every result can be traced to a specific inventory entry, flow, or rule of
this module.

Input CSV columns (header required):
    timestamp,src_ip,dst_ip,protocol,dst_port

Anomaly codes
  ZM-001 HIGH    Unrecognized device address inside an ESP.
  ZM-002 MEDIUM  Unrecognized device address in a documented non-ESP zone.
  ZM-003 HIGH    ESP asset communicating with an address outside every documented zone.
  ZM-004 MEDIUM  Unrecognized protocol/port (HIGH when either end is in an ESP).
  ZM-005 HIGH    Connection matches a documented prohibited flow.
  ZM-006 MEDIUM  Connection between known assets that no required flow documents
                 (HIGH when it reaches an ESP over an interactive or industrial service).
"""

from __future__ import annotations

import csv
from dataclasses import dataclass, asdict
from itertools import product

from .model import Inventory, ModelError

HIGH, MEDIUM = "HIGH", "MEDIUM"

EVALUATE = ("Evaluate: confirm with the asset owner whether this activity is authorized; "
            "if not, escalate under the incident response plan. Retain the related records "
            "until the evaluation is complete.")


@dataclass
class Anomaly:
    code: str
    severity: str
    src: str
    dst: str
    service: str
    count: int
    first_seen: str
    last_seen: str
    message: str


def _flow_sets(inv: Inventory, flows: list) -> tuple:
    required, prohibited = set(), set()
    for f in flows:
        target = required if f.disposition == "required" else prohibited
        for s, d, v in product(inv.resolve_assets(f.source), inv.resolve_assets(f.destination),
                               inv.resolve_services(f.service)):
            target.add((s, d, v))
    return required, prohibited


def read_observations(path: str) -> list:
    rows = []
    with open(path, newline="") as handle:
        reader = csv.DictReader(handle)
        needed = {"timestamp", "src_ip", "dst_ip", "protocol", "dst_port"}
        if not reader.fieldnames or not needed.issubset(reader.fieldnames):
            raise ModelError(f"{path}: CSV header must include {', '.join(sorted(needed))}")
        for i, row in enumerate(reader, start=2):
            try:
                port = int(row["dst_port"]) if row["dst_port"] not in ("", None) else None
            except ValueError as exc:
                raise ModelError(f"{path}:{i}: dst_port '{row['dst_port']}' is not a number") from exc
            rows.append((row["timestamp"], row["src_ip"].strip(), row["dst_ip"].strip(),
                         row["protocol"].strip().lower(), port))
    return rows


def monitor(inv: Inventory, flows: list, observations: list) -> dict:
    required, prohibited = _flow_sets(inv, flows)

    # Aggregate identical connections so each anomaly is reported once.
    groups: dict = {}
    for ts, src, dst, proto, port in observations:
        key = (src, dst, proto, port)
        g = groups.setdefault(key, {"count": 0, "first": ts, "last": ts})
        g["count"] += 1
        g["first"] = min(g["first"], ts)
        g["last"] = max(g["last"], ts)

    anomalies, baseline = [], 0
    for (src_ip, dst_ip, proto, port), g in sorted(groups.items()):
        src_a, dst_a = inv.asset_by_ip(src_ip), inv.asset_by_ip(dst_ip)
        src_z, dst_z = inv.zone_for_ip(src_ip), inv.zone_for_ip(dst_ip)
        svc = inv.service_for(proto, port)
        svc_name = svc.id if svc else f"{proto}/{port}"
        src_n = src_a.id if src_a else src_ip
        dst_n = dst_a.id if dst_a else dst_ip

        def add(code, sev, msg):
            anomalies.append(Anomaly(code, sev, src_n, dst_n, svc_name, g["count"],
                                     g["first"], g["last"], msg))

        unknown_end = False
        for ip, asset, zone in ((src_ip, src_a, src_z), (dst_ip, dst_a, dst_z)):
            if asset is None:
                unknown_end = True
                if zone is not None and zone.esp:
                    add("ZM-001", HIGH, f"Unrecognized device {ip} inside ESP zone {zone.id}.")
                elif zone is not None:
                    add("ZM-002", MEDIUM, f"Unrecognized device {ip} in zone {zone.id}.")
                else:
                    other = dst_z if ip == src_ip else src_z
                    if other is not None and other.esp:
                        add("ZM-003", HIGH, f"ESP zone {other.id} communicating with {ip}, "
                                            "which is outside every documented zone.")
        if unknown_end:
            continue

        esp_involved = inv.zones[src_a.zone].esp or inv.zones[dst_a.zone].esp
        if svc is None:
            add("ZM-004", HIGH if esp_involved else MEDIUM,
                f"Unrecognized service {proto}/{port} between documented assets.")
            continue

        t = (src_a.id, dst_a.id, svc.id)
        if t in prohibited:
            add("ZM-005", HIGH, "Connection matches a documented prohibited flow.")
        elif t in required:
            baseline += 1
        else:
            sensitive = inv.zones[dst_a.zone].esp and (svc.interactive or svc.industrial)
            add("ZM-006", HIGH if sensitive else MEDIUM,
                "Connection is not in the documented flow baseline"
                + (" and reaches an ESP over an interactive or industrial service." if sensitive else "."))

    order = {HIGH: 0, MEDIUM: 1}
    anomalies.sort(key=lambda a: (order[a.severity], a.code, a.src, a.dst))
    return {
        "inventory": inv.name,
        "observations": len(observations),
        "unique_connections": len(groups),
        "within_baseline": baseline,
        "high": sum(1 for a in anomalies if a.severity == HIGH),
        "medium": sum(1 for a in anomalies if a.severity == MEDIUM),
        "anomalies": [asdict(a) for a in anomalies],
    }


def render_text(result: dict) -> str:
    lines = [
        f"ztval monitor - {result['inventory']}",
        "",
        f"Observations:        {result['observations']}",
        f"Unique connections:  {result['unique_connections']}",
        f"Within baseline:     {result['within_baseline']}",
        f"Anomalies:           {result['high']} high, {result['medium']} medium",
        "",
    ]
    for a in result["anomalies"]:
        lines.append(f"[{a['severity']}] {a['code']} {a['src']} -> {a['dst']} ({a['service']}), "
                     f"{a['count']}x, {a['first_seen']} .. {a['last_seen']}")
        lines.append(f"    {a['message']}")
    if result["anomalies"]:
        lines += ["", EVALUATE]
    else:
        lines.append("No anomalies.")
    return "\n".join(lines)
