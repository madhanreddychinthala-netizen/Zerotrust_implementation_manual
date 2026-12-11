# Chapter 9 - Validation Checklists

[Back to contents](../README.md#contents) | Previous: [Chapter 8](08-policy-as-code-and-validation.md) | Next: [Chapter 10 - Measurement Method](10-measurement.md)

These checklists support self-assessment and independent validation. "Evidence" means an artifact that can be inspected or reproduced, not a verbal assertion. They are not a substitute for an entity's CIP compliance documentation.

> Tip: copy a checklist into a GitHub issue to track it; each item becomes a tickable task.

## 9.1 Governance and Scope

- [ ] **G-01** Charter names scope, exclusions, owners, operational authority, and test constraints.
- [ ] **G-02** Applicable systems are confirmed against the entity's CIP-002 categorization.
- [ ] **G-03** Exception process has owners, expiration, and review.
- [ ] **G-04** Change, rollback, and outage-coordination procedures are approved by operations.
- [ ] **G-05** No statement claims endorsement, compliance, or outcomes that the evidence does not show.

## 9.2 Inventory and Flow List

- [ ] **A-01** Every in-scope asset has a zone, address, owner, and role.
- [ ] **A-02** Unknown devices are investigated before they receive any access.
- [ ] **A-03** Every required flow has an owner and justification.
- [ ] **A-04** Prohibited flows are listed for corporate IT, the DMZ, PACS, and outbound from each ESP.
- [ ] **A-05** EACMS (intermediate systems) and PACS are modeled as their own zones.
- [ ] **A-06** Discovery in operational zones used passive methods or approved, scheduled active methods.

## 9.3 Segmentation

- [ ] **M-01** The validation report for the deployed rule-set version shows no ERROR findings.
- [ ] **M-02** WARNING findings are fixed or recorded as exceptions.
- [ ] **M-03** Default deny is in place at each ESP boundary and logged.
- [ ] **M-04** Interactive remote access into ESPs is possible only from the intermediate system, with MFA.
- [ ] **M-05** Polling rules name specific RTUs or gateways, not whole substation zones.
- [ ] **M-06** The DMZ cannot initiate connections into any ESP.
- [ ] **M-07** Temporary rules have expiry dates and expire.
- [ ] **M-08** Deployed firewall configuration matches the validated rule-set version.
- [ ] **M-09** Segmentation tests SG-T01 to SG-T10 pass.

## 9.4 Internal Network Security Monitoring

- [ ] **N-01** Data feed locations and their risk-based rationale are documented.
- [ ] **N-02** Coverage and known blind spots are recorded.
- [ ] **N-03** Sensors are passive and health is monitored.
- [ ] **N-04** The documented flow list is the monitoring baseline and is updated through change control.
- [ ] **N-05** Anomalies are evaluated by named analysts, with a recorded decision.
- [ ] **N-06** Data related to anomalies is retained at least until evaluation is complete.
- [ ] **N-07** Monitoring data is protected from unauthorized deletion or modification, and access to it is logged.
- [ ] **N-08** Monitoring tests MN-T01 to MN-T08 pass.

## 9.5 Response and Recovery

- [ ] **R-01** Escalation from anomaly evaluation to the incident response plan is defined and tested.
- [ ] **R-02** Containment actions on operational networks require operational approval.
- [ ] **R-03** Restoration requires a validated rule set and a monitor run without unexplained anomalies.
- [ ] **R-04** Lessons learned update the inventory, flow list, rules, and detections.
