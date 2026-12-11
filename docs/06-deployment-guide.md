# Chapter 6 - Interoperable Deployment Guide

[Back to contents](../README.md#contents) | Previous: [Chapter 5](05-nist-csf-mapping.md) | Next: [Chapter 7 - Compliance and Assurance Checklists](07-compliance-checklists.md)

## 6.1 Integration Principles

- Use standard protocols and APIs when available: syslog, CEF/LEEF, JSON, STIX/TAXII, SCIM, SAML/OIDC, OAuth, RADIUS/TACACS+, X.509, REST, webhooks, OpenTelemetry, and vendor-supported management APIs.
- Separate policy intent from vendor syntax. The canonical policy record remains the source of truth, while platform-specific implementations are generated or documented as mappings.
- Use unique IDs for assets, identities, policies, detections, cases, controls, and evidence so data can be correlated across tools.
- Preserve raw-event references and configuration versions so normalized data can be traced to the original source.
- Integrations SHALL use least-privilege service identities, encrypted transport, credential rotation, monitoring, rate limits, and error handling.

## 6.2 Canonical Integration Interfaces

| Domain | Inbound to framework | Outbound from framework |
|---|---|---|
| Identity | Users, groups, roles, risk, MFA, device binding | Step-up, session revoke, account disable request, group/role workflow |
| Endpoint | Inventory, posture, detections, process/file/network telemetry | Isolate, scan, collect evidence, kill process where approved |
| Network/security gateway | Flows, allow/deny, IPS, VPN, policy version | Dynamic object/tag, block, quarantine, policy deployment workflow |
| SIEM/NDR | Normalized events, anomalies, correlations | Cases, enrichment, search, watchlist, detection content |
| SOAR/ticketing | Case state, approvals, owner, change context | Playbook actions, tasks, notifications, evidence links |
| Vulnerability management | CVE, exploitability, exposure, asset link, remediation status | Priority based on attack path and mission impact |
| Cloud | Audit, configuration, identity, workload and flow telemetry | Security-group/tag workflow, key/token revoke, workload isolation |
| OT monitoring | Passive asset/flow/protocol anomalies | Alert and approved gateway action; operator coordination |

## 6.3 Deployment Phases

| Phase | Indicative duration | Activities | Exit artifact |
|---|---|---|---|
| Phase 0 - Authorization | 2-4 weeks | Scope, sponsor, owners, safety/privacy review, success criteria, change and incident authority | Signed pilot charter |
| Phase 1 - Baseline | 4-8 weeks | Inventory, flows, vulnerabilities, identity/admin paths, telemetry, current MTTD/MTTR, attack paths | Baseline report and current profile |
| Phase 2 - Design | 3-6 weeks | Trust zones, policy matrix, enforcement design, detections, response playbooks, rollback | Approved target architecture |
| Phase 3 - Observe | 2-6 weeks | Shadow policies, telemetry quality, model baseline, exception discovery | Tuned policy/detection set |
| Phase 4 - Enforce | 4-12 weeks | Staged microsegmentation, identity/device conditions, high-value detections, safe automation | Change records and test results |
| Phase 5 - Validate | 2-4 weeks | Positive/negative tests, attack simulation, failover, recovery, independent review | Validation and metrics report |
| Phase 6 - Operate/Improve | Ongoing | Metrics, tuning, exception expiry, drift, exercises, expansion | Quarterly improvement package |

## 6.4 Resource-Constrained Minimum Viable Deployment

1. Identify the ten most critical services and their owners, including identity, finance, public web services, backups, and at least one essential operational service where applicable.
2. Enforce MFA for remote and privileged access; separate privileged accounts; establish a hardened management path.
3. Create at least six zones: internet/DMZ, users, applications/data, identity/core, management/security, and backup/recovery; add OT/public safety where present.
4. Block direct user access to databases, backup management, identity management, and peer administrative protocols.
5. Centralize identity, endpoint, firewall, VPN, and critical server logs into a SIEM or managed detection service.
6. Implement mandatory ransomware, credential-compromise, lateral-movement, exposed-service, and telemetry-loss detections.
7. Test containment and restoration using synthetic data and nonproduction or approved pilot assets.
8. Measure the 30% vulnerability-reduction and 50% detection/response improvement targets against the baseline.

## 6.5 Production Readiness Gate

| Gate | Required condition |
|---|---|
| Scope | All in-scope services, owners, dependencies, and data classifications approved |
| Policy | No unresolved critical unknown flows; temporary rules have expiration; default deny verified |
| Identity | MFA, privileged-account separation, and service-account controls tested |
| Telemetry | Critical sources reporting with acceptable field quality and time synchronization |
| Detection | Mandatory scenarios pass; thresholds, explainability, and escalation validated |
| Response | Containment actions, safety exclusions, approval paths, and rollback tested |
| Resilience | High availability, backup isolation, restoration, and communications exercised |
| Evidence | Configurations, tests, approvals, metrics, exceptions, and validation report complete |
| Acceptance | Service owners and executive sponsor accept residual risk |
