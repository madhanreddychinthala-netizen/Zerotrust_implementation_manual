# Chapter 4 - Predictive Threat Detection and Response Protocol

[Back to contents](../README.md#contents) | Previous: [Chapter 3](03-microsegmentation-protocol.md) | Next: [Chapter 5 - NIST CSF 2.0 Functional Mapping](05-nist-csf-mapping.md)

> **Chapter objective**
> Detect ransomware, zero-day behavior, credential compromise, lateral movement, supply-chain abuse, command-and-control, exfiltration, and insider misuse early enough to contain the event before it becomes a critical service disruption.

**Figure 2. Predictive threat detection and response pipeline.**

```mermaid
flowchart LR
    T["<b>Telemetry</b><br/>Identity<br/>Endpoint<br/>Network<br/>Cloud/OT"] --> N["<b>Normalize</b><br/>Time sync<br/>Schema map<br/>Deduplicate<br/>Enrich"]
    N --> F["<b>Feature Engineering</b><br/>Behavior<br/>Graph paths<br/>Asset criticality<br/>Threat context"]
    F --> A["<b>Analytics Ensemble</b><br/>Rules<br/>Supervised ML<br/>Anomaly ML<br/>Graph analytics"]
    A --> R["<b>Risk Decision</b><br/>Score 0-100<br/>Confidence<br/>Impact<br/>Explainability"]
    R --> S["<b>Response</b><br/>Case<br/>Contain<br/>Block<br/>Recover<br/>Learn"]
```

*Human approval is required for destructive or high-impact actions; all automated actions are logged and reversible.*

## 4.1 Detection Design

The predictive protocol combines deterministic rules, statistical baselines, supervised and unsupervised machine-learning models, graph-based attack-path context, asset criticality, and threat intelligence. No single model output is treated as proof of malicious activity. Decisions use evidence fusion, confidence, potential impact, and predefined safeguards. Model results SHALL be explainable to an analyst through contributing events, features, entities, and policy context.

## 4.2 Required Telemetry

| Source | Minimum content |
|---|---|
| Identity | Authentication success/failure, MFA, token issuance, privilege changes, password resets, federation, risky sign-in, service-account use |
| Endpoint | Process creation, command line, parent/child process, file changes, encryption behavior, persistence, sensor health, isolation status |
| Network | Firewall allow/deny, DNS, proxy, VPN/ZTNA, flow records, east-west traffic, IDS/IPS, NDR metadata, TLS/server identity |
| Server/application | Operating-system security logs, application authentication, API access, database audit, web server, middleware, file access |
| Cloud/SaaS | Control-plane activity, configuration changes, access keys, storage access, security groups, workload identity, audit logs |
| Email/collaboration | Phishing indicators, malicious attachments/links, forwarding rules, OAuth grants, unusual sharing |
| Vulnerability/configuration | Asset exposure, CVE severity, exploitability, patch state, configuration drift, unsupported software |
| Threat intelligence | Indicators, tactics/techniques, exploited-vulnerability data, sector alerts, malicious infrastructure, campaign context |
| OT/public safety | Passive asset/flow data, engineering logins, configuration changes, protocol anomalies, safety alarms where approved |
| Business context | Asset owner, service criticality, maintenance window, approved change, location, department, recovery tier |

## 4.3 Collection and Data Quality Protocol

**DET-001 - Time synchronization.** All in-scope log sources SHALL synchronize to approved time sources. The SOC SHALL alert when time drift exceeds the source-specific tolerance because inaccurate time impairs correlation.

**DET-002 - Schema normalization.** Events SHALL be mapped to a common schema containing timestamp, source, destination, user, device, action, result, protocol, process/application, policy ID, asset criticality, and raw-event reference. (See [Appendix C](appendices.md#appendix-c---canonical-security-event-schema).)

**DET-003 - Source health.** The platform SHALL monitor expected event volume, last-seen time, parser errors, and field completeness. Loss of critical telemetry SHALL create an operational alert.

**DET-004 - Deduplication.** Duplicate events MAY be collapsed for analytics but raw evidence SHALL remain retrievable according to retention policy.

**DET-005 - Data minimization.** Only data necessary for cybersecurity risk management SHALL be collected. Content inspection and personal-data fields require documented purpose, access control, retention, and privacy review.

**DET-006 - Evidence integrity.** High-severity case evidence SHALL be stored with access control, audit logging, timestamp, and hash or equivalent integrity mechanism where feasible.

## 4.4 Feature Engineering

| Feature family | Examples | Purpose |
|---|---|---|
| Identity behavior | Failure rate, impossible travel, new device, privilege change, unusual access time, token reuse | Detect account takeover and privilege abuse |
| Endpoint behavior | Process rarity, mass file modification, shadow-copy deletion, unsigned binary, script interpreter chain | Detect ransomware, malware, and hands-on-keyboard activity |
| Network behavior | New destination, fan-out, beacon interval, port rarity, volume deviation, east-west path | Detect discovery, lateral movement, C2, and exfiltration |
| Service behavior | New API method, unusual database query volume, service-account interactivity, application error spike | Detect application and service-account compromise |
| Graph context | Number of reachable critical assets, shortest path to Tier 0, newly created edges, privilege inheritance | Prioritize events that can propagate broadly |
| Vulnerability context | Known exploitation, exposure, patch age, reachable service, compensating controls | Increase risk for credible exploitable paths |
| Change context | Approved maintenance, deployment, vendor session, emergency work | Reduce false positives without suppressing unrelated anomalies |
| Asset impact | Mission criticality, data sensitivity, recovery tier, public-facing status | Convert technical anomalies into operational risk |

## 4.5 Analytics Ensemble

**DET-010 - Rule analytics.** High-confidence known behaviors SHALL be implemented as deterministic correlations with documented data requirements, severity, testing, owner, and response.

**DET-011 - Supervised model.** Where labeled data is adequate, supervised models MAY classify known ransomware, credential, or intrusion behavior. Training/validation data SHALL be documented and separated to prevent leakage.

**DET-012 - Unsupervised model.** Anomaly models SHOULD identify deviations by peer group, identity, asset, service, and time. Anomaly alone SHALL not trigger destructive response.

**DET-013 - Graph analytics.** The system SHOULD calculate whether an anomalous entity has a path to critical resources and increase risk when segmentation, privilege, or trust relationships create propagation potential.

**DET-014 - Threat intelligence.** Indicators and exploited-vulnerability context SHALL enrich events but SHALL be aged, confidence-rated, and reviewed to avoid permanent blocking based on stale data.

**DET-015 - Model independence.** At least two materially different evidence sources SHOULD support automated high-impact containment, except for predefined deterministic events such as confirmed endpoint malware quarantine or explicitly prohibited network behavior.

## 4.6 Risk Scoring

The reference risk score is normalized to 0-100 and may be adapted after pilot calibration. The score combines evidence rather than replacing analyst judgment:

```text
Risk Score = 0.25 (Identity Evidence)
           + 0.20 (Endpoint Evidence)
           + 0.20 (Network Evidence)
           + 0.15 (Asset / Mission Impact)
           + 0.10 (Vulnerability and Threat Intelligence)
           + 0.10 (Behavior Deviation)

Each component is normalized to 0-100.
Confidence, data quality, and approved-change context are recorded separately.
A high impact score cannot compensate for missing evidence; a high anomaly score
alone is not proof of compromise.
```

| Score | Operational state | Default action |
|---|---|---|
| 0-29 | Informational | Retain for baseline; no case unless correlated |
| 30-49 | Low | Automated enrichment; analyst review in normal queue |
| 50-69 | Medium | Open case; validate identity, endpoint, network, and change context |
| 70-84 | High | Priority investigation; preapproved reversible containment may occur with analyst approval |
| 85-100 | Critical | Immediate escalation; execute predefined reversible containment when confidence and safety conditions are met |

## 4.7 Detection Protocols for Priority Attack Vectors

| ID | Use case | Primary evidence | Default containment |
|---|---|---|---|
| D-RAN-01 | Ransomware staging and encryption | Mass file changes, extension/entropy changes, backup/shadow-copy tampering, credential access, SMB fan-out | Isolate endpoint; block east-west SMB/admin; protect backups; open P1 case |
| D-ID-01 | Credential compromise | Unusual device/location, MFA anomalies, token misuse, failed-success sequence, privilege change | Revoke tokens; force step-up/reset; restrict critical access |
| D-LAT-01 | Lateral movement | New RDP/SMB/SSH/WinRM paths, admin share use, remote service creation, abnormal fan-out | Block source path; isolate host; collect endpoint/network evidence |
| D-SUP-01 | Supply-chain/update abuse | Unexpected software signer, update outside window, vendor account anomaly, new external destination | Suspend deployment; block vendor path; validate package and sponsor |
| D-WEB-01 | Internet-facing exploitation | WAF/IPS indicators, new child process, web shell behavior, outbound callback, service-account misuse | Isolate workload tier; preserve service through clean node; block IOCs |
| D-C2-01 | Command and control | Periodic beacon, rare domain, domain age/reputation, encrypted session anomaly, process-network link | Block destination; isolate source; search for peer indicators |
| D-EXF-01 | Data exfiltration | Large/rare outbound transfer, compression/encryption process, unusual cloud storage/API, DNS tunneling features | Rate-limit/block; preserve evidence; validate business process |
| D-INS-01 | Insider or privilege misuse | Unusual sensitive access, mass download, privilege outside role, dormant account activity | Suspend high-risk action; manager/security review; preserve audit trail |
| D-OT-01 | OT/public safety anomaly | New engineering station, unexpected protocol/function, logic/configuration change, cross-zone path | Alert operations; apply only preapproved safe containment; activate OT playbook |

A blank detection use-case template is provided in [Appendix F](appendices.md#appendix-f---detection-use-case-template).

## 4.8 Ransomware Detection Sequence

1. Correlate endpoint behavior, identity activity, network fan-out, file-server events, backup access, and current vulnerability context.
2. Calculate confidence and identify affected user, endpoint, shares, services, credentials, and reachable critical assets.
3. Check approved change and maintenance context; do not suppress unrelated high-risk behavior merely because a change window is active.
4. When critical threshold and safety conditions are met, isolate affected standard endpoints, block east-west file and remote-administration paths, revoke active sessions, and prevent access to backup management.
5. Open a P1 incident, preserve volatile evidence, identify patient zero, search peer indicators, and validate whether encryption or propagation continues.
6. Escalate to organizational leadership, legal/privacy, service owners, safety stakeholders, and external reporting channels as required by policy and law.
7. Restore only after eradication criteria, credential reset, vulnerability remediation, segmentation verification, and recovery validation are complete.

## 4.9 Automated Response Safeguards

| Control | Requirement |
|---|---|
| Reversibility | Automated actions SHALL have a documented reversal procedure and shall record the prior state. |
| Safety exclusions | Life-safety, public safety, and OT assets SHALL not be automatically isolated unless the specific action has been tested and preapproved. |
| Two-source rule | High-impact containment SHOULD require corroboration from two evidence domains or a deterministic confirmed condition. |
| Approval threshold | Destructive actions, mass account disablement, firewall changes affecting shared services, and restoration from backup require human approval. |
| Rate limiting | Automation SHALL limit the number of assets/users affected per run and stop when defined blast-radius thresholds are exceeded. |
| Logging | Every automated decision SHALL record inputs, model/rule version, score, confidence, action, approver, time, and result. |
| Break-glass | Authorized responders SHALL be able to pause automation without disabling telemetry collection or evidence preservation. |
| Post-action validation | The system SHALL verify that containment succeeded and did not create a larger service outage. |

## 4.10 Model Validation, Drift, and Explainability

**DET-020 - Predeployment validation.** Each model SHALL be tested using representative benign activity, attack simulations, and historical events. Precision, recall, false-positive rate, false-negative analysis, and time-to-detect SHALL be documented.

**DET-021 - Explainability.** An analyst SHALL be able to view the top contributing features, source events, affected entities, graph context, model/rule version, and recommended response.

**DET-022 - Drift monitoring.** Feature distribution, alert volume, precision, data-source health, and peer-group composition SHALL be monitored. Material drift triggers review, recalibration, or rollback.

**DET-023 - Version control.** Model code/configuration, features, thresholds, training data references, validation results, approvals, and deployment date SHALL be versioned.

**DET-024 - Human feedback.** Analyst dispositions SHALL feed a controlled improvement process; labels SHALL be quality-checked before retraining.

**DET-025 - Bias and privacy.** Detection features SHALL be assessed for unnecessary personal or protected information. Employment or disciplinary decisions SHALL not be made solely from an anomaly score.

## 4.11 Detection Validation Tests

| Test ID | Scenario | Method | Pass criterion |
|---|---|---|---|
| DT-T01 | Failed-success authentication sequence | Simulate repeated failures followed by success from new context | Case includes identity and device context |
| DT-T02 | Lateral movement | Authorized test host initiates prohibited admin protocols to multiple peers | Network/endpoint detection and segmentation block occur |
| DT-T03 | Ransomware behavior | Safe simulator performs rapid file modification in test share | Detection within target; test endpoint isolated; no production impact |
| DT-T04 | C2 beacon | Generate controlled periodic connection to approved test destination | Beacon feature and case created |
| DT-T05 | Exfiltration | Transfer synthetic data above baseline to approved sink | Volume/context alert and containment recommendation |
| DT-T06 | Model drift | Alter test event distribution or disable source | Data quality/drift alert produced |
| DT-T07 | False positive control | Run approved patch/deployment activity | Change context reduces severity but preserves unrelated anomalies |
| DT-T08 | Automation guardrail | Attempt action affecting more than blast-radius limit | Automation stops and escalates |
| DT-T09 | OT safety | Generate test anomaly from OT monitor without approved auto-isolation | Alert only; operator coordination required |
| DT-T10 | Evidence chain | Close test case and export evidence package | Events, score, action, timestamps, approvals, and hashes are reproducible |

## 4.12 Detection Metrics

| Metric | Definition | Pilot target |
|---|---|---|
| MTTD | Time from first attributable malicious or suspicious event to detection/case creation | Improve by at least 50% when combined with response-time objective, relative to baseline |
| MTTA | Time from alert/case creation to analyst acknowledgment | Defined by severity; P1 target in minutes, not hours |
| MTTC | Time from validated detection to effective containment | Included in 50% detection/response improvement target |
| Precision | True positive cases / all positive cases | Calibrated by use case; critical automation requires high confidence |
| Recall/coverage | Detected validated scenarios / total validated scenarios | 100% of mandatory pilot scenarios; broader operational recall measured over time |
| False positive burden | Analyst time and number of benign cases | Downward trend after tuning without loss of coverage |
| Telemetry availability | Expected critical log sources reporting within interval | At least 98% during pilot measurement windows |
| Containment success | Cases where propagation stops within defined window | Measured by scenario and service criticality |
