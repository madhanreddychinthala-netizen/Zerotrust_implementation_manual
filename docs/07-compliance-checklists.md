# Chapter 7 - Standardized Compliance and Assurance Checklists

[Back to contents](../README.md#contents) | Previous: [Chapter 6](06-deployment-guide.md) | Next: [Chapter 8 - Quantification of Anticipated Vulnerability Reduction](08-vulnerability-reduction-quantification.md)

The following checklists are designed for repeatable self-assessment and independent validation. "Evidence" means an artifact that can be reproduced or inspected, not a verbal assertion. The checklists may be mapped to additional sector or legal requirements during a specific pilot.

> Tip: copy a checklist into a GitHub issue to track it; each item becomes a tickable task.

## 7.1 Governance and Scope Checklist

- [ ] **G-01** Pilot charter identifies mission, scope, exclusions, owners, authority, safety/privacy constraints, and success criteria.
- [ ] **G-02** Current and target NIST CSF 2.0 profiles are approved.
- [ ] **G-03** Risk acceptance and exception processes have owner, expiration, and review requirements.
- [ ] **G-04** Supply-chain and vendor access requirements are documented.
- [ ] **G-05** Change, rollback, high-availability, and emergency procedures are approved.
- [ ] **G-06** Metrics include baseline source, formula, measurement window, and accountable owner.
- [ ] **G-07** Privacy and data-retention decisions are documented for telemetry and AI features.
- [ ] **G-08** No statement claims federal endorsement, membership, or completed outcomes without evidence.

## 7.2 Asset, Identity, and Dependency Checklist

- [ ] **A-01** At least 95% of in-scope assets have owner, service, criticality, data classification, technology type, and lifecycle state.
- [ ] **A-02** Unknown assets are quarantined, restricted, or tracked through an approved discovery plan.
- [ ] **A-03** Critical services have dependency diagrams and approved communication matrices.
- [ ] **A-04** Privileged, service, vendor, dormant, and break-glass accounts are inventoried.
- [ ] **A-05** Tier-0 identity/core, security management, and backup control planes are identified.
- [ ] **A-06** Internet-facing, externally managed, and unsupported assets are separately identified.
- [ ] **A-07** Vulnerabilities are linked to reachable services and mission impact, not ranked only by severity score.
- [ ] **A-08** OT/public safety assets use approved passive or safety-reviewed discovery methods.

## 7.3 Microsegmentation Checklist

- [ ] **M-01** Trust zones and enforcement points are documented and match deployed topology.
- [ ] **M-02** Default-deny rules are present at key east-west and administrative boundaries.
- [ ] **M-03** Every permanent allow rule has a business/service owner and review date.
- [ ] **M-04** Temporary and emergency rules expire automatically.
- [ ] **M-05** User endpoints cannot directly administer servers, network devices, identity, security, or backup systems.
- [ ] **M-06** Privileged access uses separate identities, MFA, compliant devices, and a controlled management path.
- [ ] **M-07** DMZ workloads cannot initiate broad connections to user or sensitive zones.
- [ ] **M-08** Application-to-database rules are resource- and service-specific.
- [ ] **M-09** Peer-to-peer SMB/RDP/SSH/WinRM or equivalent lateral protocols are restricted.
- [ ] **M-10** Backup credentials, management, and network paths are separate from routine administration.
- [ ] **M-11** Vendor access is named, sponsored, time-bound, recorded where feasible, and routed through a dedicated path.
- [ ] **M-12** OT/public safety conduits are explicit and safety-reviewed.
- [ ] **M-13** Device posture and identity risk can trigger restricted access or quarantine.
- [ ] **M-14** Policy changes have syntax review, application tests, failover, logging validation, and rollback.
- [ ] **M-15** Attack-path testing demonstrates that compromise in one zone does not provide unauthorized reach to critical zones.

## 7.4 Predictive Detection Checklist

- [ ] **D-01** Identity, endpoint, network, cloud/application, vulnerability, and business-context telemetry are integrated for pilot assets.
- [ ] **D-02** Time synchronization, source health, parser quality, and field completeness are monitored.
- [ ] **D-03** Mandatory use cases have documented logic, owner, data requirements, severity, and test evidence.
- [ ] **D-04** Model and rule versions are controlled and can be rolled back.
- [ ] **D-05** Analysts can view contributing events, features, entities, asset impact, and graph context.
- [ ] **D-06** High-impact automated containment requires corroborating evidence or a deterministic confirmed condition.
- [ ] **D-07** Life-safety, public safety, and OT automation safeguards are tested.
- [ ] **D-08** False positives, false negatives, precision, scenario coverage, MTTD, MTTC, and analyst burden are measured.
- [ ] **D-09** Data minimization, access, retention, and evidence integrity are documented.
- [ ] **D-10** Model drift and telemetry loss produce alerts and review actions.
- [ ] **D-11** Analyst feedback is quality-controlled before tuning or retraining.
- [ ] **D-12** No employment, disciplinary, or legal conclusion is made solely from an anomaly score.

## 7.5 Response and Recovery Checklist

- [ ] **R-01** Severity, escalation, decision authority, and external reporting paths are documented.
- [ ] **R-02** Ransomware, credential compromise, exposed-service, vendor/supply-chain, exfiltration, and OT/public safety playbooks are tested.
- [ ] **R-03** Containment is reversible, logged, rate-limited, and validated after execution.
- [ ] **R-04** Evidence preservation includes original event references, timestamps, actions, approvals, and integrity controls.
- [ ] **R-05** Clean restoration criteria require eradication, credential reset, vulnerability remediation, and segmentation validation.
- [ ] **R-06** Backups are isolated and restoration is tested against recovery objectives.
- [ ] **R-07** Communications address executives, service owners, employees, public information, legal/privacy, partners, and authorities as applicable.
- [ ] **R-08** Lessons learned update inventory, policies, detections, response, recovery, training, and risk acceptance.
