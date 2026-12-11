# Chapter 3 - Segmentation Implementation Protocol

[Back to contents](../README.md#contents) | Previous: [Chapter 2](02-reference-architecture.md) | Next: [Chapter 4 - Internal Network Security Monitoring Protocol](04-internal-network-security-monitoring.md)

> **Chapter objective**
> Create enforceable, testable, and reversible rules that permit only documented communication, restrict lateral movement toward control systems, and allow a compromised device to be isolated without disrupting unaffected operations.

## 3.1 Control Model

Segmentation in this playbook is more than adding VLANs. Each permitted communication is a documented edge between a named source, a named destination, and a named service, with an owner and a reason. Enforcement may be at Electronic Access Points, at internal firewalls between zones, on routers and switches with access lists, or on host firewalls where devices support them. The intended result is a communication graph in which every permitted edge is documented and every other edge is denied at a boundary or reported by monitoring inside it.

## 3.2 Step 1 - Asset and Service Discovery

**SEG-001 - Inventory.** For each zone in scope, identify servers, workstations, network devices, RTUs, gateways, relays, HMIs, EACMS, PACS, monitoring systems, backup systems, and third-party connections. Combine engineering drawings, configuration records, switch and firewall data, passive network observation, and owner interviews.
*Evidence: inventory file, reconciliation notes, owner sign-off.*

**SEG-002 - Identity binding.** Link each asset to a zone, an address, an owner, and a role. Unknown devices are recorded and investigated; they do not receive production access.
*Evidence: inventory fields complete for all in-scope assets, or listed gaps with owners.*

**SEG-003 - Passive-first discovery in operational zones.** In control center and substation ESPs, use passive monitoring and engineering records before any active scanning. Any active scan is approved by the system owner and operations and scheduled in a maintenance window.
*Evidence: approved scan plan and window.*

## 3.3 Step 2 - Build the Documented Flow List

**SEG-010 - Observation.** Observe in-scope traffic passively for at least 14 days, and longer where monthly or seasonal activity matters (for example, scheduled backups or periodic engineering access). Obtain emergency and infrequent flows from owners and procedures.

**SEG-011 - Flow record.** Each flow records source, destination, service, disposition, owner, and justification. The machine-readable format is described in [Chapter 8](08-policy-as-code-and-validation.md#82-the-documented-flow-list).

**SEG-012 - Disposition.** Every observed or proposed flow is classified as **required** (with an owner and reason) or **prohibited**. Anything not listed is undocumented. Undocumented flows are never turned into permanent allow rules without owner approval.

**SEG-013 - Prohibited flows.** Write down the communications that must never happen, such as corporate IT into any ESP, the DMZ into any ESP, or ESP systems out to corporate IT. Listing them lets the validation harness prove that the rule set blocks them and lets monitoring flag them if they ever occur.

## 3.4 Step 3 - Write the Rule Set as Policy-as-Code

Rules are written in the vendor-neutral format described in [Chapter 8](08-policy-as-code-and-validation.md#83-the-rule-set). Addresses and firewall object names are derived from the inventory, so the text files remain the source of truth and each platform's configuration is a translation of them.

### Standard rule order

| Order | Layer | Purpose |
|---|---|---|
| 1 | Emergency and safety rules | Narrow rules needed to preserve safe operation. |
| 2 | Quarantine | Deny isolated devices. |
| 3 | Intermediate-system access | Interactive remote access into ESPs only from the intermediate system. |
| 4 | Control-system service flows | Documented polling, front-end, historian, and engineering flows. |
| 5 | Supporting services | ESP-local directory, time, logging to monitoring, backup. |
| 6 | Data leaving the ESP | One-way push to the DMZ replica. |
| 7 | Default deny | Deny everything else and log it. |

### Baseline communication matrix

| Source | Destination | Flow | Disposition | Condition |
|---|---|---|---|---|
| Corporate IT | Any ESP | Any | Prohibited | Use the DMZ replica or the intermediate system |
| Corporate IT | Intermediate system | Gateway access | Required | MFA, named administrators |
| Intermediate system | Control center ESP | SSH/RDP to named systems | Required | MFA, session recording, named targets |
| IT/OT DMZ | Any ESP | Any initiated connection | Prohibited | Data is pushed out, never pulled in |
| Control center ESP | IT/OT DMZ | Historian push to replica | Required | One direction only |
| Control center ESP | Substation ESP | DNP3 / IEC 61850 to named RTUs and gateways | Required | Named front-end processors only |
| Substation ESP | Substation ESP | Gateway to relays at the same site | Required | Same site, named devices |
| Any ESP | Monitoring | Logs and network data feeds | Required | One direction |
| Control center ESP | Backup | Backup protocol | Required | Dedicated credentials and schedule |
| PACS | Any ESP | Any | Prohibited | PACS logs to monitoring only |
| Any ESP | Corporate IT / internet | Any | Prohibited | No direct outbound access |

## 3.5 Step 4 - Validate Before Deployment

**SEG-020 - Harness check.** Before each change window, run the validation harness on the proposed rule set. The change does not proceed with any ERROR finding open. WARNING findings are fixed or recorded as exceptions.
*Evidence: the validation report for the version of the rule set being deployed.*

**SEG-021 - What the check proves.** The harness evaluates every source, destination, and service combination the rules touch, first match wins, and reports (a) required flows the rules would block, (b) prohibited flows the rules would permit, (c) interactive remote access into an ESP that does not come from the intermediate system, (d) permissions no documented flow needs, and (e) rule-hygiene problems: missing owners, missing or passed review dates, expired temporary rules, rules that can never match, and "any" rules. See [Chapter 8](08-policy-as-code-and-validation.md#84-validation-checks).

## 3.6 Interactive Remote Access and Vendor Access

**SEG-030 - Single path.** Interactive remote access into an ESP passes through the intermediate system, with multi-factor authentication, encryption terminating at the intermediate system, and session logging. The harness reports any rule that allows SSH, RDP, or another service marked interactive into an ESP from anywhere else (finding ZV-005).

**SEG-031 - Individual accounts.** Each vendor user has an individually attributable account. Shared vendor accounts are limited to documented break-glass use.

**SEG-032 - Sponsor and time limit.** A named sponsor approves each vendor's targets, services, purpose, and access window. Temporary rules carry an **expires** date.

**SEG-033 - Supply-chain controls.** Software and firmware updates are obtained through approved channels, verified by signature or hash where available, tested, and deployed through the controlled administration path.

## 3.7 Substation and Field Device Considerations

- Do not assume agents can be installed on RTUs, relays, or HMIs; enforce at the network.
- Permit polling only from named front-end processors to named RTUs or gateways. Avoid zone-wide rules that also reach relays (the worked example shows how the harness catches this).
- Keep engineering access to relays local to the site, or route it through the intermediate system with operations approval.
- Define fail-safe behavior so that loss of a security device does not create an unsafe condition, and coordinate every change with operations and protection engineering.

## 3.8 Change, Rollback, and High Availability

1. Create a change record with scope, affected systems, rule diff, validation report, test cases, monitoring plan, rollback conditions, and owners.
2. Run the validation harness and attach the report.
3. Back up the current configuration and confirm high-availability synchronization and management access.
4. Apply to the standby unit or a limited scope first where the platform supports it.
5. Run positive and negative tests ([3.9](#39-segmentation-validation-tests)), a failover test where required, and confirm logging.
6. Roll back immediately if operational communication, safety, authentication, logging, or management access is affected.
7. Record results and owner acceptance.

## 3.9 Segmentation Validation Tests

| Test ID | Scenario | Action | Pass criterion |
|---|---|---|---|
| SG-T01 | Documented flow | Operator console reaches the EMS service | Allowed and logged |
| SG-T02 | Corporate into ESP | Corporate workstation attempts any connection to the control center ESP | Denied and logged |
| SG-T03 | DMZ into ESP | DMZ replica attempts to connect to the ESP historian | Denied and logged |
| SG-T04 | Remote access path | Administrator connects through the intermediate system with MFA | Allowed, recorded |
| SG-T05 | Remote access bypass | Administrator attempts SSH/RDP into the ESP directly | Denied and logged |
| SG-T06 | Polling scope | Front-end processor attempts DNP3 to a relay not on the flow list | Denied, or reported by monitoring if inside one zone |
| SG-T07 | Vendor expiry | Vendor session continues past its approved window | Terminated |
| SG-T08 | Backup isolation | Corporate credentials attempt to reach the backup server | Denied |
| SG-T09 | Failover | Enforcement point fails over during an approved test | Rules and logging remain effective |
| SG-T10 | Rollback | A new rule causes a defined failure | Prior rule set restored within the recovery objective |

A blank test case template is provided in [Appendix C](appendices.md#appendix-c---test-case-template).

## 3.10 Evidence Package

- Inventory and documented flow list, with owner approvals.
- Rule set versions and the validation report for each deployed version.
- Change records, test results, failover and rollback evidence.
- Samples of denied and permitted traffic at each Electronic Access Point.
- Exception register.
