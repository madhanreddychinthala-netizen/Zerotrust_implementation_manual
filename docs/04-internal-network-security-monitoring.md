# Chapter 4 - Internal Network Security Monitoring Protocol

[Back to contents](../README.md#contents) | Previous: [Chapter 3](03-microsegmentation-protocol.md) | Next: [Chapter 5 - Alignment with NERC CIP-015-1](05-cip-015-mapping.md)

> **Chapter objective**
> Collect network data from inside each Electronic Security Perimeter, detect communication that departs from the documented baseline, evaluate it, and keep and protect the data needed to do so.

## 4.1 Approach

Segmentation decides what may cross a boundary. Internal network security monitoring (INSM) watches what actually happens inside the boundary, where an attacker who has already gained a foothold would move between systems. This playbook's monitoring is deterministic: it compares each observed connection with the inventory and the documented flow list. That makes every alert explainable ("this connection is not on the flow list", "this address is not in the inventory") and keeps the method usable by utilities without data-science staff.

The same flow list drives both enforcement and monitoring, so the two cannot drift apart without the validation harness reporting it.

## 4.2 Step 1 - Choose Network Data Feed Locations (risk-based)

**INSM-001 - Collection points.** For each ESP in scope, choose where to collect network data (SPAN ports, network TAPs, or flow exports from switches) and write down why. A documented rationale should consider:

- which segments carry control traffic (front-end processor to RTU, EMS to front end, gateway to relays);
- where interactive remote access and vendor sessions arrive;
- where the ESP connects to the DMZ, monitoring, and backup zones;
- switch capabilities and the operational risk of adding taps or mirror sessions; and
- whether encrypted traffic limits what can be seen, and what metadata is still available.

**INSM-002 - Coverage record.** Keep a table of collection points, the segments and devices each one sees, and known blind spots with a plan or accepted risk for each.
*Evidence: data feed rationale and coverage table ([Appendix B](appendices.md#appendix-b---insm-data-feed-record)).*

**INSM-003 - Passive collection.** Sensors in operational networks are passive. They do not send traffic into control networks.

## 4.3 Step 2 - Establish the Baseline

**INSM-010 - Baseline from documentation.** The baseline is the documented flow list (required flows), not simply "whatever was seen during learning". Traffic observed during the observation period ([SEG-010](03-microsegmentation-protocol.md#33-step-2---build-the-documented-flow-list)) is reviewed with owners and either documented as required or investigated.

**INSM-011 - Change control.** When a new system or flow is approved, the inventory and flow list are updated in the same change, so monitoring does not report authorized activity as anomalous.

## 4.4 Step 3 - Detect Anomalous Activity

The harness's **monitor** command ([Chapter 8](08-policy-as-code-and-validation.md#85-the-monitor)) reads observed connections exported from the sensors or flow collector and reports:

| Code | Severity | What it means |
|---|---|---|
| ZM-001 | HIGH | An address that is not in the inventory is communicating inside an ESP (possible rogue or unmanaged device). |
| ZM-002 | MEDIUM | An address that is not in the inventory is communicating in a documented non-ESP zone. |
| ZM-003 | HIGH | An ESP system is communicating with an address outside every documented zone. |
| ZM-004 | MEDIUM / HIGH | A protocol or port not in the service inventory (HIGH when either end is in an ESP). |
| ZM-005 | HIGH | A connection matches a documented prohibited flow. |
| ZM-006 | MEDIUM / HIGH | A connection between known assets that no required flow documents (HIGH when it reaches an ESP over an interactive or industrial service). |

Additional deterministic detections that utilities commonly add, using their sensor platform's protocol decoding:

| ID | Detection | Example evidence |
|---|---|---|
| D-OT-01 | Control commands from an unexpected source | DNP3 operate or IEC 61850 control from a host other than the documented front-end processor |
| D-OT-02 | Configuration or firmware activity outside a change window | Relay setting upload, RTU program download, engineering protocol session |
| D-OT-03 | New engineering or interactive session | SSH, RDP, or vendor engineering tool session not through the intermediate system |
| D-NET-01 | Scanning or broad fan-out inside an ESP | One host contacting many addresses or ports in a short period |
| D-NET-02 | Unexpected outbound communication | Any ESP connection toward the internet or corporate IT |
| D-NET-03 | Loss of monitoring | A sensor or collector stops reporting (gaps are blind spots) |

## 4.5 Step 4 - Evaluate and Decide

**INSM-020 - Evaluation.** Each anomaly is evaluated by a named analyst, who records: what was observed, which systems were involved, whether the owner confirms it as authorized, the decision, and the time of each step.

**INSM-021 - Outcomes.** The evaluation ends in one of: (a) authorized but undocumented, so the flow list is updated through change control; (b) misconfiguration, so it is corrected; (c) suspected malicious or unexplained, so it is escalated under the incident response plan ([Chapter 11](11-incident-response-recovery.md)).

**INSM-022 - No automatic blocking of operational traffic.** Monitoring does not automatically block control-system communication. Containment that could affect grid operations is decided by people with operational authority.

## 4.6 Step 5 - Retain Data

**INSM-030 - Retention.** Network data and records related to an anomaly are kept at least until its evaluation is complete. Utilities may keep more, based on storage, investigation needs, and their own policies. Data unrelated to any anomaly need not be kept for that reason alone.
*Evidence: retention procedure and collector configuration showing retention settings.*

## 4.7 Step 6 - Protect the Data

**INSM-040 - Protection.** Collected and retained monitoring data is protected against unauthorized deletion or modification: access is restricted to named roles, administrative access goes through the intermediate system, the log store is write-protected or append-only where supported, and access to it is itself logged.
*Evidence: access list, storage configuration, and access logs.*

## 4.8 Validation Tests

| Test ID | Scenario | Method | Pass criterion |
|---|---|---|---|
| MN-T01 | Documented traffic | Replay or generate only documented flows | No anomalies reported |
| MN-T02 | Unknown device | Connect an approved test laptop inside a test ESP segment | ZM-001 reported |
| MN-T03 | Prohibited flow | Generate a test connection from corporate IT toward the ESP in a lab | Denied at the boundary; ZM-005 if it is seen inside |
| MN-T04 | Undocumented control flow | Front-end processor test connection to a device not on the flow list (lab) | ZM-006 HIGH |
| MN-T05 | Unknown service | Test connection on an unused port between documented assets (lab) | ZM-004 |
| MN-T06 | Sensor loss | Stop a sensor in a test window | Loss-of-monitoring alert |
| MN-T07 | Retention | Close a test anomaly and retrieve its data | Data available until evaluation closed |
| MN-T08 | Protection | Attempt to delete retained data with a non-authorized account | Denied and logged |

Tests that generate traffic run in a lab, a test segment, or an approved window, never against energized protection or control equipment without operations approval.
