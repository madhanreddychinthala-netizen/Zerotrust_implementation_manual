# Chapter 1 - Purpose, Scope, Design Principles, and Governance

[Back to contents](../README.md#contents) | Next: [Chapter 2 - Reference Architecture](02-reference-architecture.md)

## 1.1 Purpose

The purpose of this manual is to provide a technically specific implementation path for reducing the probability, spread, and operational impact of ransomware, credential compromise, supply-chain intrusion, exploitation of internet-facing services, insider misuse, and state-sponsored activity across critical-infrastructure and essential-service environments. The manual emphasizes localized containment so that compromise of one user, server, application, vendor connection, workload, or site does not automatically create access to unrelated critical services.

## 1.2 Scope

- Critical-infrastructure enterprise networks, public-facing services, finance and human-resources systems, emergency-service interfaces, healthcare, water/wastewater, energy, transportation, communications, operational-technology support networks, backup systems, identity services, remote access, and hybrid-cloud resources.
- Network, host, identity, application, data, cloud, and operational technology segmentation controls.
- Telemetry collection, detection engineering, predictive analytics, incident triage, containment, restoration, and post-incident improvement.
- Pilot measurement, evidence retention, independent validation, and production-readiness criteria.
- Interoperability with existing SIEM, SOAR, EDR, NDR, identity, firewall, NAC, cloud, vulnerability-management, and ticketing platforms.

Excluded from the pilot unless separately authorized are destructive testing against live public safety or operational technology systems, changes that bypass safety interlocks, collection of unnecessary personal data, and fully autonomous destructive remediation.

## 1.3 Design Principles

| ID | Principle | Operational meaning |
|---|---|---|
| DP-01 | Never trust solely because of network location | Every request is evaluated using identity, device, resource, environmental, and behavioral context. |
| DP-02 | Protect resources, not only network perimeters | Policy is written around critical services, data, applications, and operational functions. |
| DP-03 | Default deny and explicit allow | Unapproved east-west and administrative traffic is blocked and logged. |
| DP-04 | Least privilege and time-bound access | Privileges are limited by role, resource, protocol, time, location, device posture, and task. |
| DP-05 | Assume breach and contain locally | Controls minimize reachable attack paths and preserve unaffected services. |
| DP-06 | Observe continuously | Identity, endpoint, network, cloud, and application telemetry feed policy and detection. |
| DP-07 | Human-governed automation | Automation accelerates containment but remains explainable, logged, reversible, and subject to approval thresholds. |
| DP-08 | Open, interoperable implementation | The framework uses standard interfaces and data schemas rather than requiring a single vendor. |
| DP-09 | Safety and service continuity | Critical-infrastructure and OT changes are staged, tested, and reversible; availability and safety constraints override convenience. |
| DP-10 | Evidence-ready operation | Every control has an owner, test method, evidence source, review frequency, and exception process. |

## 1.4 Governance Model

| Role | Primary accountability | Required decisions/evidence |
|---|---|---|
| Executive sponsor | Mission alignment, risk acceptance, funding, and interdepartmental authority | Approved target profile, accepted residual risks, quarterly status review |
| CIO/IT director | Technology ownership and service prioritization | Asset and service owners, implementation calendar, maintenance windows |
| Security architect | Reference architecture, trust zones, policy standards, and exception review | Approved segmentation design, control mappings, design decisions |
| Network engineering lead | Enforcement points, routing, firewall, VPN, high availability, and rollback | Rule base, topology, change records, failover tests |
| Identity/endpoint lead | Identity assurance, MFA, device posture, PAM, EDR, and endpoint policy | Identity inventory, privileged roles, device compliance reports |
| SOC/IR lead | Telemetry, analytics, triage, containment, reporting, and lessons learned | Detection catalog, playbooks, cases, MTTD/MTTR metrics |
| Application/service owner | Business flow validation and service acceptance | Approved communication matrix, application test results |
| Privacy/legal/compliance | Data minimization, retention, legal obligations, and reporting | Privacy review, retention schedule, notification decision records |
| Independent validator | Control testing and outcome verification | Test plan, findings, reproducible evidence, signed validation report |

## 1.5 Risk Acceptance and Exception Control

**GOV-EX-01 - Documented exception.** Any deviation from default-deny, MFA, logging, segmentation, or approved response thresholds SHALL identify the business need, affected assets, compensating controls, owner, approval authority, creation date, expiration date, and review frequency.

**GOV-EX-02 - Time limit.** Routine exceptions SHALL expire within 90 days unless reapproved. Emergency exceptions SHALL expire within 72 hours or at the end of the incident, whichever occurs first.

**GOV-EX-03 - Evidence.** The exception register SHALL be reviewed monthly and included in pilot metrics because unmanaged exceptions can recreate lateral attack paths.

An exception request template is provided in [Appendix E](appendices.md#appendix-e---exception-request-template).
