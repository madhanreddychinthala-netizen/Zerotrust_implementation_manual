# Chapter 8 - Policy-as-Code and the Validation Harness

[Back to contents](../README.md#contents) | Previous: [Chapter 7](07-small-utility-edition.md) | Next: [Chapter 9 - Validation Checklists](09-validation-checklists.md)

This chapter defines the plain-text formats used by the playbook and the **ztval** tool that checks them. The tool is in [ztval/](../ztval/), its tests are in [tests/](../tests/), and the worked example is in [examples/synthetic-utility/](../examples/synthetic-utility/). It needs Python 3.11 or later and no third-party packages.

## 8.1 The Inventory

The inventory (TOML) lists zones, assets, and services.

```toml
[[zone]]
id = "CC-ESP"
name = "Control center Electronic Security Perimeter"
cidrs = ["10.20.0.0/16"]
esp = true            # inside an Electronic Security Perimeter
impact = "high"       # informational: high | medium | low | none
kind = "general"      # general | eacms | pacs | monitoring

[[asset]]
id = "scada-fe-01"
zone = "CC-ESP"
ip = "10.20.10.21"
role = "SCADA front-end processor"

[[service]]
id = "dnp3"
protocol = "tcp"
port = 20000
industrial = true     # control-system protocol
# interactive = true  # set for SSH, RDP and other interactive access
```

A zone with **kind = "eacms"** holds intermediate systems. It is the only zone from which interactive services may enter an ESP without a finding.

## 8.2 The Documented Flow List

```toml
[[flow]]
id = "F-002"
source = "scada-fe-01"        # asset id, zone id, or "any"
destination = "sub1-rtu-01"
service = "dnp3"              # service id or "any"
disposition = "required"      # required | prohibited
owner = "SCADA engineering"
justification = "Polling and control of substation 1."

[[flow]]
id = "P-001"
source = "CORP"
destination = "CC-ESP"
service = "any"
disposition = "prohibited"
```

## 8.3 The Rule Set

Rules are evaluated top-down; the first matching rule decides. Anything that matches no rule gets the default action, which must be **deny**.

```toml
[policy]
default_action = "deny"

[[rule]]
id = "R-020"
source = "scada-fe-01"
destination = "sub1-rtu-01"
service = "dnp3"
action = "allow"              # allow | deny
owner = "SCADA engineering"
justification = "F-002"
review_date = 2027-06-30
# expires = 2027-01-31        # for temporary rules
```

The rule set describes intent in a vendor-neutral way. Translating each rule into a specific firewall's syntax is a separate, platform-specific step; keeping the rule ID in the firewall rule's name or comment preserves the link back to this file.

## 8.4 Validation Checks

**ztval validate** expands every rule and flow into concrete (source asset, destination asset, service) combinations, decides each one the way the firewall would (first match, then default), and reports:

| Code | Severity | Finding |
|---|---|---|
| ZV-001 | ERROR | Default action is not deny. |
| ZV-002 | ERROR | A rule names an asset, zone, or service that is not in the inventory. |
| ZV-003 | ERROR | A required flow would be blocked. |
| ZV-004 | ERROR | A prohibited flow would be permitted. |
| ZV-005 | ERROR | Interactive remote access into an ESP from somewhere other than an EACMS (intermediate system) zone. |
| ZV-006 | WARNING | An allow rule uses "any". |
| ZV-007 | WARNING | An allow rule has no owner or no justification. |
| ZV-008 | WARNING | An allow rule has no review date, or it has passed. |
| ZV-009 | WARNING | A temporary rule's expiry date has passed. |
| ZV-010 | WARNING | A rule can never match because earlier rules already decide everything it covers. |
| ZV-011 | WARNING / ERROR | An allow rule permits combinations no required flow needs (ERROR when they reach an ESP over an interactive or industrial service). |

It also reports counts: required combinations permitted, prohibited combinations blocked, and excess permitted combinations. The exit status is 1 when there is any ERROR, so the check can block a change automatically. **--json** produces machine-readable output.

## 8.5 The Monitor

**ztval monitor** reads observed connections in CSV form:

```text
timestamp,src_ip,dst_ip,protocol,dst_port
2026-12-01T10:02:11Z,10.10.1.21,10.20.20.41,tcp,3389
```

It groups repeated connections and reports anomalies ZM-001 to ZM-006 as described in [Chapter 4](04-internal-network-security-monitoring.md#44-step-3---detect-anomalous-activity). The exit status is 1 when there is any HIGH anomaly.

## 8.6 Pattern Library

These patterns are the building blocks of the example rule sets. Replace the asset and zone names with your own.

| Pattern | Flow list entry | Rule |
|---|---|---|
| Remote administration through the intermediate system | intermediate system to named ESP host, SSH or RDP, required; corporate IT to ESP, any, prohibited | Allow jump host to named host on the named service only |
| Front-end polling | named front-end processor to named RTU or gateway, DNP3 or IEC 61850, required | One rule per RTU or per documented group; never the whole substation zone |
| Historian push replication | ESP historian to DMZ replica, required; DMZ to ESP, any, prohibited | Allow outbound from the ESP historian only |
| Business access to operational data | corporate workstation to DMZ replica, HTTPS, required | Allow to the replica, never to the ESP historian |
| Logging to monitoring | ESP zone to collector, syslog, required | Allow from the zone to the collector on the logging service only |
| ESP-local services | ESP zone to ESP directory and time server, required | Allow on LDAPS and NTP to the named server |
| Backup | ESP zone to backup server, backup protocol, required | Allow to the named backup server; no reverse rule |
| Temporary vendor access | intermediate system to named host, required, with sponsor | Allow with **expires** set; the harness reports it once expired |

## 8.7 Worked Example

The [synthetic example utility](../examples/synthetic-utility/) has a control center ESP, two substations in a substation ESP zone, a DMZ, an intermediate system, monitoring, backup, and PACS. Everything in it is fictional.

### Step 1 - Validate the draft rule set

[rules-draft.toml](../examples/synthetic-utility/rules-draft.toml) contains mistakes commonly found in real rule bases: a zone-wide polling rule, a missing jump-host rule replaced by a direct corporate RDP rule, a legacy pull from the DMZ into the ESP, a duplicate rule, and an "any" rule.

```text
$ python -m ztval validate --inventory examples/synthetic-utility/inventory.toml \
    --flows examples/synthetic-utility/flows.toml \
    --rules examples/synthetic-utility/rules-draft.toml --as-of 2026-12-11
ztval validate - Synthetic Example Utility (fictional)
As of 2026-12-11

Rules evaluated:                 17
Required combinations permitted: 30 / 31
Prohibited combinations blocked: 459 / 462
Excess permitted combinations:   150 (3 interactive/industrial into an ESP)

[ERROR] ZV-003 F-009: Required flow is blocked for 1 of 1 combination(s) by default.
    e.g. ras-jump-01 -> ops-ws-01 (rdp)
[ERROR] ZV-004 P-001: Prohibited flow is permitted for 2 combination(s) by R-120.
    e.g. corp-ws-01 -> ops-ws-01 (rdp)
    e.g. corp-ws-02 -> ops-ws-01 (rdp)
[ERROR] ZV-004 P-003: Prohibited flow is permitted for 1 combination(s) by R-130.
    e.g. hist-dmz-01 -> hist-cc-01 (historian)
[ERROR] ZV-005 R-120: Interactive remote access into an ESP bypasses the intermediate system (2 combination(s)).
    e.g. corp-ws-01 -> ops-ws-01 (rdp)
    e.g. corp-ws-02 -> ops-ws-01 (rdp)
[ERROR] ZV-011 R-020: Rule permits 1 combination(s) that no documented required flow needs, including 1 interactive/industrial combination(s) into an ESP.
    e.g. scada-fe-01 -> sub1-relay-01 (dnp3)
[ERROR] ZV-011 R-120: Rule permits 2 combination(s) that no documented required flow needs, including 2 interactive/industrial combination(s) into an ESP.
    e.g. corp-ws-01 -> ops-ws-01 (rdp)
    e.g. corp-ws-02 -> ops-ws-01 (rdp)
[WARNING] ZV-006 R-150: Allow rule uses 'any' for source, service.
[WARNING] ZV-007 R-120: Allow rule has no owner.
[WARNING] ZV-008 R-120: Allow rule has no valid review_date.
[WARNING] ZV-009 R-120: Temporary rule expired on 2026-10-31 but is still present.
[WARNING] ZV-010 R-140: Rule can never match: every combination it covers is already decided by earlier rule(s) R-060.
[WARNING] ZV-011 R-130: Rule permits 1 combination(s) that no documented required flow needs.
    e.g. hist-dmz-01 -> hist-cc-01 (historian)
[WARNING] ZV-011 R-150: Rule permits 146 combination(s) that no documented required flow needs.
    e.g. bkp-01 -> insm-col-01 (backup)
    e.g. bkp-01 -> insm-col-01 (dnp3)
    e.g. bkp-01 -> insm-col-01 (historian)

Result: 6 error(s), 7 warning(s) - FAIL
```

What the findings mean:

- **ZV-003 F-009** - the jump-host rule for operator-console support is missing, so the documented path is blocked.
- **ZV-004 P-001, ZV-005 R-120** - the direct corporate RDP rule added as a workaround opens a prohibited path into the ESP and bypasses the intermediate system. It also has no owner, no review date, and a lapsed expiry (ZV-007, ZV-008, ZV-009).
- **ZV-011 R-020** - polling was allowed to the whole substation zone, which also exposes the protective relay to DNP3 from the front-end processor.
- **ZV-004 P-003** - the legacy pull replication lets the DMZ connect into the ESP.
- **ZV-010 R-140** - a duplicate rule that can never match.
- **ZV-006, ZV-011 R-150** - an "any" rule to the collector that permits many undocumented combinations.

### Step 2 - Fix and re-validate

[rules-remediated.toml](../examples/synthetic-utility/rules-remediated.toml) narrows R-020 to the two RTUs, adds the jump-host rule R-075, and removes R-120 through R-150.

```text
$ python -m ztval validate --inventory examples/synthetic-utility/inventory.toml \
    --flows examples/synthetic-utility/flows.toml \
    --rules examples/synthetic-utility/rules-remediated.toml --as-of 2026-12-11
ztval validate - Synthetic Example Utility (fictional)
As of 2026-12-11

Rules evaluated:                 15
Required combinations permitted: 31 / 31
Prohibited combinations blocked: 462 / 462
Excess permitted combinations:   0 (0 interactive/industrial into an ESP)

No findings.

Result: 0 error(s), 0 warning(s) - PASS
```

### Step 3 - Monitor observed traffic

[observed-connections.csv](../examples/synthetic-utility/observed-connections.csv) holds one synthetic day of connections inside and around the ESPs: the documented flows plus six planted events.

```text
$ python -m ztval monitor --inventory examples/synthetic-utility/inventory.toml \
    --flows examples/synthetic-utility/flows.toml \
    --observed examples/synthetic-utility/observed-connections.csv
ztval monitor - Synthetic Example Utility (fictional)

Observations:        80
Unique connections:  19
Within baseline:     13
Anomalies:           5 high, 1 medium

[HIGH] ZM-001 10.30.1.99 -> sub1-relay-01 (iec61850-mms), 2x, 2026-12-01T09:14:05Z .. 2026-12-01T09:15:40Z
    Unrecognized device 10.30.1.99 inside ESP zone SUB-ESP.
[HIGH] ZM-003 hist-cc-01 -> 203.0.113.50 (https), 1x, 2026-12-01T13:45:09Z .. 2026-12-01T13:45:09Z
    ESP zone CC-ESP communicating with 203.0.113.50, which is outside every documented zone.
[HIGH] ZM-004 ems-app-01 -> hist-cc-01 (tcp/4444), 1x, 2026-12-01T14:20:00Z .. 2026-12-01T14:20:00Z
    Unrecognized service tcp/4444 between documented assets.
[HIGH] ZM-005 corp-ws-01 -> ops-ws-01 (rdp), 1x, 2026-12-01T10:02:11Z .. 2026-12-01T10:02:11Z
    Connection matches a documented prohibited flow.
[HIGH] ZM-006 scada-fe-01 -> sub1-relay-01 (dnp3), 1x, 2026-12-01T11:30:00Z .. 2026-12-01T11:30:00Z
    Connection is not in the documented flow baseline and reaches an ESP over an interactive or industrial service.
[MEDIUM] ZM-006 ems-app-01 -> ems-dc-01 (smb), 1x, 2026-12-01T15:05:00Z .. 2026-12-01T15:05:00Z
    Connection is not in the documented flow baseline.

Evaluate: confirm with the asset owner whether this activity is authorized; if not, escalate under the incident response plan. Retain the related records until the evaluation is complete.
```

Each line is a starting point for the evaluation step in [4.5](04-internal-network-security-monitoring.md#45-step-4---evaluate-and-decide): an unknown device in the substation network, an ESP historian reaching an undocumented external address, an unknown port inside the control center, an attempted corporate RDP session that reached the ESP, DNP3 to a relay that is not on the flow list, and an undocumented file-sharing connection.

### Reproducing the example

The unit tests in [tests/test_ztval.py](../tests/test_ztval.py) assert these exact results, and the [test workflow](../.github/workflows/tests.yml) runs them on every change.
