"""Validate a proposed rule set against the documented traffic-flow list.

The rule set is evaluated top-down, first match wins, with the policy's
default action applied when no rule matches. Every (source asset,
destination asset, service) combination is evaluated, so the result shows
exactly what the rule set would permit, not what its authors intended.

Finding codes
  ZV-001 ERROR    Default action is not "deny".
  ZV-002 ERROR    Rule references an unknown asset, zone, or service.
  ZV-003 ERROR    A documented required flow is not permitted.
  ZV-004 ERROR    A documented prohibited flow is permitted.
  ZV-005 ERROR    Interactive remote access into an ESP that does not
                  originate from an EACMS (intermediate system) zone.
  ZV-006 WARNING  Allow rule uses "any" for source, destination, or service.
  ZV-007 WARNING  Allow rule has no owner or no justification.
  ZV-008 WARNING  Allow rule has no review date, or the review date has passed.
  ZV-009 WARNING  Temporary rule has expired but is still present.
  ZV-010 WARNING  Rule can never match because earlier rules cover it.
  ZV-011 WARNING  Allow rule permits combinations no documented flow requires
          (ERROR when the excess reaches an ESP over an interactive or
          industrial service).
"""

from __future__ import annotations

import datetime as dt
from dataclasses import dataclass, field, asdict
from itertools import product

from .model import ANY, Inventory, ModelError

ERROR, WARNING = "ERROR", "WARNING"


@dataclass
class Finding:
    code: str
    severity: str
    subject: str
    message: str
    examples: list = field(default_factory=list)


@dataclass
class Report:
    inventory: str
    as_of: str
    findings: list
    metrics: dict

    @property
    def errors(self) -> int:
        return sum(1 for f in self.findings if f.severity == ERROR)

    @property
    def warnings(self) -> int:
        return sum(1 for f in self.findings if f.severity == WARNING)

    def to_dict(self) -> dict:
        return {"inventory": self.inventory, "as_of": self.as_of,
                "errors": self.errors, "warnings": self.warnings,
                "metrics": self.metrics, "findings": [asdict(f) for f in self.findings]}


def _expand(inv: Inventory, src: str, dst: str, svc: str) -> set:
    return {(s, d, v) for s, d, v in product(inv.resolve_assets(src),
                                             inv.resolve_assets(dst),
                                             inv.resolve_services(svc)) if s != d}


def _fmt(t: tuple) -> str:
    return f"{t[0]} -> {t[1]} ({t[2]})"


def _date(value: str):
    try:
        return dt.date.fromisoformat(value[:10])
    except ValueError:
        return None


def validate(inv: Inventory, flows: list, default_action: str, rules: list,
             as_of: dt.date | None = None) -> Report:
    as_of = as_of or dt.date.today()
    findings: list = []

    if default_action != "deny":
        findings.append(Finding("ZV-001", ERROR, "policy",
                                f"default_action is '{default_action or 'unset'}'; it must be 'deny'."))

    # Resolve each rule to the concrete combinations it matches.
    resolved = []
    for rule in rules:
        try:
            resolved.append((rule, _expand(inv, rule.source, rule.destination, rule.service)))
        except ModelError as exc:
            findings.append(Finding("ZV-002", ERROR, rule.id, str(exc)))

    # First-match evaluation of every combination any rule or flow touches.
    decision: dict = {}
    covered: set = set()
    for rule, tuples in resolved:
        effective = tuples - covered
        if not effective:
            earlier = sorted({decision[t][1] for t in tuples}) if tuples else []
            findings.append(Finding(
                "ZV-010", WARNING, rule.id,
                "Rule can never match: every combination it covers is already decided by "
                f"earlier rule(s) {', '.join(earlier) or '(none - rule matches nothing)'}."))
        for t in effective:
            decision[t] = (rule.action, rule.id)
        covered |= tuples

    def decide(t):
        # An unset or invalid default is treated as allow, so its exposure is visible.
        return decision.get(t, ("deny" if default_action == "deny" else "allow", "default"))

    required, prohibited = set(), set()
    for flow in flows:
        tuples = _expand(inv, flow.source, flow.destination, flow.service)
        if flow.disposition == "required":
            required |= tuples
            blocked = sorted(t for t in tuples if decide(t)[0] != "allow")
            if blocked:
                by = sorted({decide(t)[1] for t in blocked})
                findings.append(Finding(
                    "ZV-003", ERROR, flow.id,
                    f"Required flow is blocked for {len(blocked)} of {len(tuples)} combination(s) "
                    f"by {', '.join(by)}.", [_fmt(t) for t in blocked[:3]]))
        else:
            prohibited |= tuples
            allowed = sorted(t for t in tuples if decide(t)[0] == "allow")
            if allowed:
                by = sorted({decide(t)[1] for t in allowed})
                findings.append(Finding(
                    "ZV-004", ERROR, flow.id,
                    f"Prohibited flow is permitted for {len(allowed)} combination(s) "
                    f"by {', '.join(by)}.", [_fmt(t) for t in allowed[:3]]))

    # Per-rule checks on allow rules.
    excess_total, excess_esp_total = 0, 0
    for rule, tuples in resolved:
        if rule.action != "allow":
            continue
        effective = {t for t in tuples if decision.get(t, (None, None))[1] == rule.id}

        ira = sorted(t for t in effective
                     if inv.services[t[2]].interactive
                     and inv.zone_of(t[1]).esp
                     and not inv.zone_of(t[0]).esp
                     and inv.zone_of(t[0]).kind != "eacms")
        if ira:
            findings.append(Finding(
                "ZV-005", ERROR, rule.id,
                "Interactive remote access into an ESP bypasses the intermediate system "
                f"({len(ira)} combination(s)).", [_fmt(t) for t in ira[:3]]))

        broad = [n for n, v in (("source", rule.source), ("destination", rule.destination),
                                ("service", rule.service)) if v == ANY]
        if broad:
            findings.append(Finding("ZV-006", WARNING, rule.id,
                                    f"Allow rule uses 'any' for {', '.join(broad)}."))
        if not rule.owner or not rule.justification:
            missing = [n for n, v in (("owner", rule.owner), ("justification", rule.justification)) if not v]
            findings.append(Finding("ZV-007", WARNING, rule.id,
                                    f"Allow rule has no {' or '.join(missing)}."))
        review = _date(rule.review_date) if rule.review_date else None
        if review is None:
            findings.append(Finding("ZV-008", WARNING, rule.id, "Allow rule has no valid review_date."))
        elif review < as_of:
            findings.append(Finding("ZV-008", WARNING, rule.id,
                                    f"Review date {review} has passed (as of {as_of})."))

        excess = sorted(effective - required)
        if excess:
            sensitive = [t for t in excess if inv.zone_of(t[1]).esp
                         and (inv.services[t[2]].interactive or inv.services[t[2]].industrial)]
            excess_total += len(excess)
            excess_esp_total += len(sensitive)
            findings.append(Finding(
                "ZV-011", ERROR if sensitive else WARNING, rule.id,
                f"Rule permits {len(excess)} combination(s) that no documented required flow needs"
                + (f", including {len(sensitive)} interactive/industrial combination(s) into an ESP." if sensitive else "."),
                [_fmt(t) for t in (sensitive or excess)[:3]]))

    for rule in rules:
        if rule.expires:
            exp = _date(rule.expires)
            if exp is not None and exp < as_of:
                findings.append(Finding("ZV-009", WARNING, rule.id,
                                        f"Temporary rule expired on {exp} but is still present."))

    required_ok = sum(1 for t in required if decide(t)[0] == "allow")
    prohibited_ok = sum(1 for t in prohibited if decide(t)[0] != "allow")
    metrics = {
        "rules": len(rules),
        "required_combinations": len(required),
        "required_permitted": required_ok,
        "prohibited_combinations": len(prohibited),
        "prohibited_blocked": prohibited_ok,
        "excess_permitted_combinations": excess_total,
        "excess_into_esp_interactive_or_industrial": excess_esp_total,
    }
    order = {ERROR: 0, WARNING: 1}
    findings.sort(key=lambda f: (order[f.severity], f.code, f.subject))
    return Report(inv.name, as_of.isoformat(), findings, metrics)


def render_text(report: Report) -> str:
    m = report.metrics
    lines = [
        f"ztval validate - {report.inventory}",
        f"As of {report.as_of}",
        "",
        f"Rules evaluated:                 {m['rules']}",
        f"Required combinations permitted: {m['required_permitted']} / {m['required_combinations']}",
        f"Prohibited combinations blocked: {m['prohibited_blocked']} / {m['prohibited_combinations']}",
        f"Excess permitted combinations:   {m['excess_permitted_combinations']}"
        f" ({m['excess_into_esp_interactive_or_industrial']} interactive/industrial into an ESP)",
        "",
    ]
    if not report.findings:
        lines.append("No findings.")
    for f in report.findings:
        lines.append(f"[{f.severity}] {f.code} {f.subject}: {f.message}")
        for ex in f.examples:
            lines.append(f"    e.g. {ex}")
    lines += ["", f"Result: {report.errors} error(s), {report.warnings} warning(s)"
              + (" - FAIL" if report.errors else " - PASS")]
    return "\n".join(lines)
