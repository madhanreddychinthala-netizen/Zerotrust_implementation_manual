# Chapter 10 - Pilot Governance, Validation, and National Scaling

[Back to contents](../README.md#contents) | Previous: [Chapter 9](09-incident-response-recovery.md) | Next: [Chapter 11 - Alignment with ANCHOR-CI and Other Federal Initiatives](11-federal-alignment.md)

## 10.1 Pilot Selection

The initial critical-infrastructure pilot SHOULD select services that are operationally important, measurable, and safe to segment. A recommended scope includes one internet-facing mission service, one internal enterprise application, the privileged management path, and backup/recovery controls. Emergency-service or operational-technology systems may be included only when operational leadership approves the testing, continuity, and safety plan.

## 10.2 Pilot Charter Requirements

| Element | Required content |
|---|---|
| Mission problem | Specific services and attack vectors addressed |
| Scope and exclusions | Assets, identities, sites, clouds, departments, OT/public safety limits |
| Baseline | Inventory, LCVI components, attack paths, MTTD, MTTC, service disruption history where available |
| Target outcomes | At least 30% exploitable vulnerability reduction and at least 50% detection/response improvement, plus service-specific criteria |
| Authority | Change, containment, shutdown, rollback, reporting, and risk acceptance authority |
| Safety/privacy | Protected systems, data minimization, retention, testing limitations |
| Evidence | Artifacts, owners, storage, integrity, independent validation method |
| Exit criteria | Production readiness, residual risk, unresolved findings, next phase |

## 10.3 Independent Validation

- The validator SHALL not be the sole implementer of the control being tested.
- Test cases SHALL include approved access, denied access, noncompliant device, compromised identity, lateral movement, ransomware simulation, telemetry loss, high-availability failover, rollback, and clean recovery.
- The validator SHALL reproduce a sample of LCVI calculations, timestamps, rule logic, and evidence links.
- Findings SHALL be classified by impact and must identify whether they invalidate a target claim.
- The final report SHALL distinguish implemented, partially implemented, planned, and not applicable controls.

## 10.4 Scaling Pattern

| Stage | Scale | Standardization output |
|---|---|---|
| Pilot 1 | One organization and selected services | Initial architecture, control catalog, baseline method, lessons learned |
| Pilot 2 | Second organization or healthcare/utility environment | Interoperability validation and cross-environment differences |
| Expansion | 5-7 organizations across sectors | Sector-neutral baseline, reusable guides, metrics, training, procurement language |
| National adoption | 25-40 and later 75-100+ organizations under the long-term scaling roadmap | Community profiles, sector extensions, standardized evidence and continuous improvement |

## 10.5 Dissemination Package

- Public or controlled technical implementation guide with vendor-neutral policy models.
- Resource-constrained quick-start guide and maturity-based deployment options.
- NIST CSF 2.0 profile, CISA CPG crosswalk, and sector-specific extension templates.
- Compliance and validation checklists, evidence catalog, and pilot scorecard.
- Training modules for executives, architects, network engineers, SOC analysts, service owners, and incident responders.
- Anonymized pilot findings, reproducible test methods, limitations, and lessons learned.
- Procurement requirements for interoperable logging, policy APIs, identity integration, evidence export, and safe automation.
