# Chapter 5 - NIST Cybersecurity Framework 2.0 Functional Mapping

[Back to contents](../README.md#contents) | Previous: [Chapter 4](04-predictive-threat-detection.md) | Next: [Chapter 6 - Interoperable Deployment Guide](06-deployment-guide.md)

NIST CSF 2.0 organizes cybersecurity outcomes under six functions: Govern, Identify, Protect, Detect, Respond, and Recover. This manual maps the framework to all six functions and places governance, risk ownership, and measurable improvement at the center of implementation.

| CSF function | Key CSF 2.0 categories | Framework implementation |
|---|---|---|
| GOVERN | GV.OC, GV.RM, GV.RR, GV.PO, GV.OV, GV.SC | Document control; target profile; risk and exception policy; roles; supply-chain/vendor access; oversight metrics; ANCHOR-CI alignment |
| IDENTIFY | ID.AM, ID.RA, ID.IM | Asset/service inventory; dependency mapping; attack-path and vulnerability analysis; current/target posture; lessons learned |
| PROTECT | PR.AA, PR.AT, PR.DS, PR.PS, PR.IR | MFA/PAM; device posture; microsegmentation; secure administration; data/backup isolation; platform hardening; resilience |
| DETECT | DE.CM, DE.AE | Identity, endpoint, network, cloud, application, and OT monitoring; anomaly and adverse-event analysis; model/rule validation |
| RESPOND | RS.MA, RS.AN, RS.CO, RS.MI | Case management; incident analysis; communication; reversible containment; credential/session revocation; reporting |
| RECOVER | RC.RP, RC.CO | Restoration priorities; clean recovery; backup validation; segmentation verification; stakeholder communication; improvement cycle |

## 5.1 Govern

The framework establishes a target cybersecurity profile, accountable owners, risk thresholds, exception and supply-chain controls, evidence requirements, review cycles, and measurable pilot objectives. Governance prevents segmentation and detection from becoming isolated tools without mission ownership.

## 5.2 Identify

The asset, identity, service, dependency, vulnerability, and attack-path inventory creates the factual baseline required to prioritize critical functions and locate exploitable paths. Improvement findings are fed back to every chapter.

## 5.3 Protect

Identity assurance, device posture, least privilege, microsegmentation, controlled administration, backup separation, platform security, secure vendor access, and workforce procedures reduce the probability and spread of compromise.

## 5.4 Detect

Continuous monitoring and adverse-event analysis combine multiple evidence domains to discover compromise and predict propagation before a localized event becomes a cross-department or cross-sector disruption.

## 5.5 Respond

Incident management, analysis, communication, and mitigation procedures convert detections into safe, reversible containment. Playbooks are linked to named decision authorities, operational stakeholders, and critical-service owners.

## 5.6 Recover

Recovery restores prioritized operations from trusted sources, validates identity and segmentation before reconnecting systems, communicates status, and records lessons that update risk, policy, analytics, and training.

## 5.7 Crosswalk to Supporting Federal Guidance

| Source | Use in this manual |
|---|---|
| NIST SP 800-207, Zero Trust Architecture | Policy engine/administrator/enforcement concepts; identity, device, telemetry, and microsegmentation approaches. |
| NIST SP 1800-35, Implementing a Zero Trust Architecture | Interoperable implementation patterns, example deployment concepts, and reproducible technical guidance. |
| NIST SP 800-61 Rev. 3 | Incident response integrated across CSF 2.0; preparation, detection, response, recovery, and continuous improvement. |
| CISA Zero Trust Maturity Model 2.0 | Maturity across identity, devices, networks, applications/workloads, and data, supported by visibility/analytics, automation/orchestration, and governance. |
| CISA Cross-Sector Cybersecurity Performance Goals | Prioritized, measurable, high-impact baseline actions applicable to critical infrastructure and smaller organizations. |
| NIST AI Risk Management Framework 1.0 | Governance, measurement, management, transparency, and monitoring for AI-enabled detection components. |

Full citations are listed in [References](references.md).
