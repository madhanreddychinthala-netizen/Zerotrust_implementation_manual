# Appendices A-G - Templates, Schemas, and Glossary

[Back to contents](../README.md#contents) | Previous: [Chapter 12](12-capability-mapping-execution-plan.md) | Next: [Appendix H - References](references.md)

- [Appendix A - Canonical Asset and Service Inventory Fields](#appendix-a---canonical-asset-and-service-inventory-fields)
- [Appendix B - Canonical Policy Record](#appendix-b---canonical-policy-record)
- [Appendix C - Canonical Security Event Schema](#appendix-c---canonical-security-event-schema)
- [Appendix D - Pilot Test Case Template](#appendix-d---pilot-test-case-template)
- [Appendix E - Exception Request Template](#appendix-e---exception-request-template)
- [Appendix F - Detection Use-Case Template](#appendix-f---detection-use-case-template)
- [Appendix G - Glossary](#appendix-g---glossary)

## Appendix A - Canonical Asset and Service Inventory Fields

| Field | Definition |
|---|---|
| asset_id | Unique immutable identifier |
| hostname_resource_name | Human-readable and platform name |
| asset_type | Endpoint, server, network, cloud, OT, application, data, security |
| owner_department | Business owner and department |
| technical_owner | Responsible support group |
| service_id | Business/technical service supported |
| criticality | Critical, high, moderate, low |
| data_classification | Public, internal, confidential, regulated, safety-sensitive |
| zone | Current and target trust zone |
| identity_binding | User, service, workload, certificate, device identity |
| exposure | Internet, partner, internal, isolated |
| management_tier | Tier 0, 1, 2, non-admin |
| recovery_tier | R0-R3 and RTO/RPO |
| vulnerability_state | Critical/high vulnerabilities and exploitability |
| control_state | EDR, MDM, encryption, logging, backup, segmentation |
| dependencies | Upstream/downstream assets/services |
| vendor_support | Vendor and access method |
| lifecycle | Production, test, development, decommissioning, unknown |
| evidence_link | Source and last verification |
| last_reviewed | Date and reviewer |

## Appendix B - Canonical Policy Record

| Field | Required content |
|---|---|
| policy_id | Unique ID |
| version | Policy version |
| source_subject | Identity/role/workload/device/zone |
| destination_resource | Named resource/service/zone |
| service_protocol | Protocol, port, API, application signature |
| conditions | MFA, posture, risk, time, location, ticket |
| decision | Allow, deny, restrict, quarantine, inspect |
| logging | Required events/fields |
| owner | Business and technical owner |
| justification | Mission/business purpose |
| effective_date | Deployment date |
| review_date | Next review |
| expiration | Automatic expiry if temporary |
| exception_id | Linked exception if any |
| test_cases | Positive, negative, failover, rollback |
| platform_mapping | Vendor-specific implementation references |
| evidence | Change, export, logs, test results |

## Appendix C - Canonical Security Event Schema

| Field | Definition |
|---|---|
| event_time | Normalized timestamp and source timestamp |
| ingest_time | Collection timestamp |
| event_id | Unique identifier |
| source_product | Originating tool |
| raw_reference | Pointer to original event |
| user_identity | User/service/workload identity |
| device_id | Source device/asset |
| source_zone | Source trust zone |
| destination_resource | Target asset/service |
| destination_zone | Target trust zone |
| action_result | Allow, deny, success, failure, quarantine |
| protocol_application | Protocol, port, application/API |
| process_context | Process, parent, command line/hash as approved |
| policy_id | Enforcement/detection policy |
| asset_criticality | Mission impact |
| vulnerability_context | Relevant exposure/exploitability |
| threat_context | Indicator/campaign/technique confidence |
| behavior_features | Deviation and peer-group values |
| risk_score | 0-100 and component scores |
| confidence | Low/medium/high or numeric |
| change_context | Approved change/vendor/maintenance |
| case_id | Incident/case link |
| privacy_class | Retention/access handling |
| integrity | Hash/signature or repository control |

## Appendix D - Pilot Test Case Template

| Field | Entry |
|---|---|
| Test ID | |
| Requirement/control | |
| Objective | |
| Scope/assets | |
| Preconditions | |
| Safety constraints | |
| Steps | |
| Expected result | |
| Actual result | |
| Evidence link | |
| Pass/fail | |
| Finding/severity | |
| Remediation owner/date | |
| Independent reviewer/date | |

## Appendix E - Exception Request Template

| Field | Entry |
|---|---|
| Exception ID | |
| Requested by / owner | |
| Requirement affected | |
| Assets/services | |
| Business/safety need | |
| Risk introduced | |
| Compensating controls | |
| Monitoring | |
| Approval authority | |
| Start date | |
| Expiration date | |
| Review frequency | |
| Closure evidence | |

## Appendix F - Detection Use-Case Template

| Field | Entry |
|---|---|
| Detection ID/name | |
| Threat/use case | |
| Objective | |
| Required telemetry | |
| Logic/model/features | |
| Asset/identity context | |
| Severity and thresholds | |
| Explainability output | |
| Automated actions | |
| Safety and approval guardrails | |
| Test method | |
| Expected false positives | |
| Owner/review frequency | |
| Model/rule version | |
| Evidence/metrics | |

## Appendix G - Glossary

| Term | Definition |
|---|---|
| Attack path | A sequence of reachable technical or privilege relationships an attacker could use to move from an entry point to a target. |
| East-west traffic | Traffic between internal systems, workloads, sites, or services rather than traffic entering or leaving the organization. |
| LCVI | Localized Cyber Vulnerability Index; the pilot-specific weighted exposure model defined in [Chapter 8](08-vulnerability-reduction-quantification.md). |
| Microsegmentation | Fine-grained isolation and policy enforcement around resources, workloads, identities, devices, applications, or zones. |
| MTTD | Mean or median time to detect; the manual recommends reporting the selected statistic and absolute values. |
| MTTC | Mean or median time to contain. |
| Policy enforcement point | A component that enables, monitors, restricts, or terminates a connection based on policy. |
| Predictive threat detection | Use of rules, behavior analytics, machine learning, graph context, and threat intelligence to identify activity likely to represent or precede compromise. |
| Shadow mode | Monitoring proposed policy outcomes without enforcing the deny action. |
| Tier 0 | Identity and core control systems whose compromise can provide broad authority or undermine security controls. |
| Zero Trust | A resource-centered architecture that does not grant implicit trust based solely on location or ownership and continuously evaluates access context. |
