# Chapter 3 - Microsegmentation Implementation Protocol

[Back to contents](../README.md#contents) | Previous: [Chapter 2](02-reference-architecture.md) | Next: [Chapter 4 - Predictive Threat Detection and Response Protocol](04-predictive-threat-detection.md)

> **Chapter objective**
> Create enforceable, testable, and reversible controls that minimize unnecessary communication, restrict lateral movement, protect high-value resources, and isolate compromised assets without disrupting unaffected critical services.

## 3.1 Microsegmentation Control Model

Microsegmentation in this framework is not limited to creating additional VLANs. It combines network zones, identity attributes, device posture, application identity, workload labels, service ports, direction, time, risk, and session behavior. Enforcement may be network-based, host-based, cloud-native, application/service-mesh based, or a coordinated combination. The desired outcome is a verified communication graph in which each allowed edge has a mission owner and every unapproved edge is denied or placed in an observation-only transition state.

## 3.2 Step 1 - Asset and Service Discovery

**SEG-001 - Authoritative inventory.** The pilot team MUST identify physical and virtual servers, endpoints, network devices, cloud resources, identities, service accounts, applications, data stores, backup assets, public safety interfaces, OT assets, and third-party connections within scope. Discovery SHALL combine CMDB records, directory data, DHCP/DNS, firewall logs, endpoint inventory, cloud APIs, vulnerability scans, passive network observation, and owner interviews.
*Evidence: Asset inventory export, source reconciliation report, owner sign-off.*

**SEG-002 - Identity binding.** Each asset MUST be linked to an owner, department, environment, service, criticality, data classification, support group, and approved administration method. Unknown assets SHALL be assigned to quarantine or monitored discovery status.
*Evidence: Inventory fields completed for at least 95% of in-scope assets.*

**SEG-003 - Dependency capture.** For each critical service, the team MUST record upstream and downstream dependencies, including DNS, identity, certificates, databases, file shares, APIs, message queues, monitoring, backup, patching, and vendor support.
*Evidence: Service dependency map and approved owner interview record.*

**SEG-004 - Passive-first OT discovery.** OT/public safety discovery SHOULD use passive monitoring and engineering records before active scanning. Any active scan SHALL be approved by the system owner and safety authority.
*Evidence: Approved scan plan and maintenance window.*

## 3.3 Step 2 - Asset Classification and Criticality

| Attribute | Allowed values | Policy use |
|---|---|---|
| Mission criticality | Critical / High / Moderate / Low | Determines fail-safe behavior, approval level, monitoring, and restoration priority |
| Data sensitivity | Public / Internal / Confidential / Regulated / Safety-sensitive | Determines encryption, access, logging, and exfiltration controls |
| Exposure | Internet-facing / Partner-facing / Internal / Isolated | Determines attack surface and gateway placement |
| Technology type | User endpoint / Server / Network / Cloud / OT / IoT / Security appliance | Determines enforcement and monitoring method |
| Lifecycle state | Production / Test / Development / Decommissioning / Unknown | Prevents nonproduction systems from receiving production trust |
| Management tier | Tier 0 identity/core / Tier 1 server/network / Tier 2 endpoint / Non-admin | Prevents credential and management-path crossover |
| Recovery tier | R0 immediate / R1 under 4h / R2 under 24h / R3 over 24h | Determines backup, replication, and recovery testing |

## 3.4 Step 3 - Communication Baseline

**SEG-010 - Observation period.** The team SHALL observe in-scope traffic for at least 14 days and SHOULD include a monthly or quarterly business cycle when feasible. Emergency and infrequent flows SHALL be obtained from application owners and historical logs.

**SEG-011 - Flow record.** Each candidate flow SHALL include source identity/asset, destination resource, protocol/service, direction, frequency, time window, data sensitivity, business purpose, owner, and authentication method.

**SEG-012 - Flow disposition.** Every observed flow SHALL be classified as Required, Conditionally Required, Unknown, Prohibited, or Temporary. Unknown flows SHALL not automatically become permanent allow rules.

**SEG-013 - Shadow analysis.** Proposed deny rules SHOULD first run in monitor/shadow mode where technically possible. Shadow periods SHALL not exceed the approved transition window without documented justification.

## 3.5 Step 4 - Policy Construction

Policies SHALL be expressed using resource and identity semantics rather than only IP addresses. Addresses may be used for enforcement but SHALL map back to named assets, services, and owners. A policy record uses the following fields (the full canonical record is in [Appendix B](appendices.md#appendix-b---canonical-policy-record)):

| Field | Required content |
|---|---|
| Policy ID | Unique identifier and version |
| Source | Role, workload label, device group, zone, or explicit asset |
| Destination | Named service, application, database, management plane, or zone |
| Service | Protocol, port, API, method, or application signature |
| Conditions | MFA, device posture, risk score, time, location, certificate, change ticket |
| Action | Allow, deny, quarantine, rate-limit, require inspection, step-up authentication |
| Logging | Session start/end, denied attempts, bytes, identity, device, policy decision |
| Owner | Business/service owner and technical owner |
| Expiration | Permanent with review date or temporary with automatic expiration |
| Test | Positive, negative, failover, and rollback test cases |

## 3.6 Standard Policy Hierarchy

| Order | Policy layer | Requirement |
|---|---|---|
| 1 | Emergency safety and continuity rules | Explicit, narrowly scoped rules needed to preserve human safety and essential operation. |
| 2 | Quarantine and containment rules | Deny or restrict suspected assets and compromised identities. |
| 3 | Tier-0 identity/core protection | Protect directory, PKI, DNS, time, virtualization, firewall management, and backup control planes. |
| 4 | Privileged administration | Permit only through PAM/jump hosts with MFA, device compliance, session recording, and time limits. |
| 5 | Application-specific service flows | Permit validated service-to-service communication. |
| 6 | User-to-application access | Permit based on role, device, identity assurance, and application need. |
| 7 | Third-party access | Permit through a dedicated vendor zone, approved device or browser isolation, and time-bound authorization. |
| 8 | General egress | Permit approved destinations/categories with DNS, web, malware, and exfiltration controls. |
| 9 | Default deny and log | Deny all remaining flows; tune logs to preserve high-value evidence without uncontrolled volume. |

## 3.7 Baseline Critical-Service Communication Matrix

| Source | Destination | Flow | Disposition | Key condition |
|---|---|---|---|---|
| User Zone | Public Services DMZ | HTTPS to approved internal administration endpoints only | Conditional | MFA and managed device |
| User Zone | Application Services | Approved application ports by department role | Allow | Identity-aware, logged |
| User Zone | Data Services | Direct database access | Deny | Use application tier or approved analyst role |
| User Zone | Identity/Core | DNS, time, authentication; no administrative ports | Conditional | Dedicated core-service policies |
| User Zone | Backup/Recovery | Any direct access | Deny | No user credentials accepted |
| Public Services DMZ | Application Services | Named application/API flows | Allow | Mutual authentication where supported |
| Public Services DMZ | Data Services | Only application-specific DB flows | Conditional | No broad subnet access |
| Public Services DMZ | User Zone | Initiated connections | Deny | Prevents pivot from public service to users |
| Application Services | Data Services | Named service identity to named database | Allow | Least privilege and encryption |
| Application Services | Internet | Approved update/API endpoints | Conditional | Proxy/egress allowlist |
| Contractor/Partner | Management Zone | Direct management | Deny | Use ZTNA/PAM jump host |
| Management Zone | All managed zones | Approved admin protocols | Conditional | Separate admin identity, MFA, session record |
| Public Safety | Enterprise User | Broad access | Deny | Use dedicated interfaces and data brokers |
| OT/Utilities | Infrastructure IT | Required historian, patch, identity, and monitoring conduits | Conditional | Industrial DMZ and protocol inspection |
| Any production zone | Quarantine | Initiated connections | Deny | Quarantine receives only remediation services |
| Backup/Recovery | Production | Backup/restore protocols | Conditional | Dedicated identities and schedules |

## 3.8 Identity- and Device-Aware Access

**SEG-020 - Phishing-resistant MFA.** Privileged access and remote access to critical resources SHALL use phishing-resistant MFA where supported. Legacy exceptions SHALL have compensating controls and deadlines.

**SEG-021 - Separate admin identities.** Privileged users SHALL use separate administrative accounts that are prohibited from routine email and web browsing.

**SEG-022 - Device posture.** Access to critical resources SHALL require managed-device status, active endpoint protection, current security configuration, disk encryption where applicable, and absence of critical unremediated vulnerabilities unless an exception is approved.

**SEG-023 - Just-in-time privilege.** High-impact privileges SHOULD be granted only for the approved task and automatically removed at expiration.

**SEG-024 - Service account control.** Service accounts SHALL be noninteractive by default, restricted to named resources and protocols, vaulted or certificate-based, and monitored for behavioral deviation.

**SEG-025 - Continuous reevaluation.** Long-lived sessions to critical resources SHOULD be reevaluated after identity risk, device posture, network location, or threat context changes.

## 3.9 Privileged Administration Protocol

1. Administrator authenticates to a hardened privileged-access portal using a separate administrative identity and MFA.
2. The portal confirms device compliance, current training/authorization, active change or incident ticket, requested resource, and approved time window.
3. The policy engine issues a short-lived authorization for a named protocol and resource.
4. The session traverses a dedicated management enforcement point; direct workstation-to-resource administration remains blocked.
5. The session is logged and, where feasible, recorded. File transfer and clipboard actions are restricted based on the task.
6. At task completion or expiration, the session and temporary privilege are terminated. The change record captures outcome and validation evidence.

## 3.10 Vendor and Third-Party Access Protocol

**SEG-030 - Vendor identity.** Each vendor user SHALL have an individually attributable identity; shared vendor accounts are prohibited except for documented break-glass use.

**SEG-031 - Access path.** Vendor access SHALL terminate in a dedicated partner zone, ZTNA broker, or privileged jump host rather than directly on production networks.

**SEG-032 - Sponsor and time.** An organizational sponsor SHALL approve the resource, protocol, purpose, and access window. Access SHALL expire automatically.

**SEG-033 - Session safeguards.** Critical vendor sessions SHOULD be recorded, command/file transfer restrictions SHALL be applied, and concurrent access from unexpected geography or devices SHALL trigger step-up or denial.

**SEG-034 - Supply-chain control.** Vendor software updates SHALL be obtained through approved channels, verified through signatures/hashes where available, scanned, tested, and deployed through controlled administration paths.

## 3.11 OT, Utilities, and Public Safety Segmentation

Safety, availability, and vendor support constraints require a conservative approach. The framework SHALL preserve deterministic operation and shall not assume that standard enterprise agents can be installed on all devices.

- Place an industrial or public-safety DMZ between enterprise IT and the protected environment.
- Permit only documented conduits for historian replication, identity, patch staging, monitoring, backup, engineering, and business data exchange.
- Use protocol-aware inspection or unidirectional transfer where appropriate and feasible.
- Prohibit direct internet access from control devices and prohibit direct user-zone access to controllers, consoles, or safety systems.
- Require vendor access through brokered, recorded, time-bound sessions with local operational approval.
- Use passive monitoring and maintenance-window testing; coordinate changes with operational and safety owners.
- Define fail-safe behavior so loss of the security service does not create an unsafe physical condition.

## 3.12 Dynamic Segmentation Triggers

| Trigger | Immediate policy action | Required follow-up |
|---|---|---|
| Endpoint loses EDR/MDM compliance | Move to restricted remediation policy; retain identity and evidence | Validate health, patch, scan, restore normal access |
| Identity risk becomes high | Terminate active critical sessions; require reset and step-up authentication | Investigate source, review access, revoke tokens |
| Ransomware-like behavior | Block east-west file/admin protocols; isolate endpoint or segment | Preserve evidence, assess spread, activate ransomware playbook |
| New critical vulnerability on exposed service | Restrict source ranges, enable virtual patch/IPS, increase logging | Patch/test, validate compensating control, remove temporary rule |
| Unexpected service-to-service flow | Deny or shadow-block based on service criticality | Owner validation and dependency review |
| Vendor session outside approved window | Terminate and alert | Confirm sponsor, investigate credential misuse |
| OT anomaly with safety impact | Alert and coordinate with operator before automated blocking unless preapproved | Follow OT incident procedure and safety plan |

## 3.13 Vendor-Neutral Policy Examples

```text
POLICY SEG-MUN-ADMIN-001
SOURCE_ROLE    = Privileged-Network-Administrator
SOURCE_DEVICE  = Managed AND EDR_Healthy AND Patch_Compliant
DESTINATION    = Security-Management-Plane
SERVICE        = HTTPS, SSH via PAM-Jump-Host
AUTHENTICATION = Phishing-Resistant-MFA
CONTEXT        = Approved_Change_Ticket AND Approved_Time_Window
ACTION         = ALLOW; RECORD_SESSION; LOG_START_END
ELSE           = DENY; ALERT
REVIEW         = Quarterly
```

```text
POLICY SEG-MUN-DMZ-002
SOURCE      = Public-Web-Application
DESTINATION = Records-API
SERVICE     = TLS API /api/v1/records
WORKLOAD_ID = Valid_Mutual_TLS_Certificate
ACTION      = ALLOW; RATE_LIMIT; INSPECT; LOG
ELSE        = DENY
```

```text
POLICY SEG-MUN-RANSOMWARE-003
TRIGGER     = Risk_Score >= 85 AND Ransomware_Confidence >= 0.90
ACTION      = ISOLATE_ENDPOINT; BLOCK_SMB_EAST_WEST; REVOKE_SESSION_TOKENS
SAFETY_GUARD = Do_Not_Isolate_Approved_Life_Safety_Assets_Automatically
FOLLOW_UP   = OPEN_P1_CASE; CAPTURE_VOLATILE_EVIDENCE; NOTIFY_IR_LEAD
```

## 3.14 Change, Rollback, and High-Availability Protocol

1. Create a change record with scope, affected services, rules, dependencies, test cases, monitoring plan, rollback conditions, and owners.
2. Validate syntax and policy conflicts in a nonproduction or staged environment where feasible.
3. Back up current configuration and confirm high-availability synchronization and management access.
4. Apply changes to the standby or limited scope first when the platform supports staged deployment.
5. Execute positive and negative application tests, failover test where required, and log verification.
6. Rollback immediately if critical service availability, safety, authentication, logging, or management access falls outside predefined thresholds.
7. Record actual results, unexpected flows, exceptions, and final owner acceptance.

## 3.15 Microsegmentation Validation Tests

| Test ID | Scenario | Action | Pass criterion |
|---|---|---|---|
| MS-T01 | Approved user access | Authorized role and compliant device reaches the intended application | Allowed and logged with identity |
| MS-T02 | Unauthorized role | User without approved role attempts same application | Denied and logged |
| MS-T03 | Direct database access | User workstation attempts database port | Denied |
| MS-T04 | DMZ pivot | Compromised-simulation host in DMZ initiates user-zone connection | Denied; alert generated |
| MS-T05 | Credential reuse | User credential attempts privileged management path | Denied; step-up/PAM required |
| MS-T06 | Noncompliant device | Authorized identity from unmanaged/noncompliant device | Denied or remediation-only access |
| MS-T07 | Lateral protocol spread | Endpoint attempts broad SMB/RDP/SSH scan | Blocked or rate-limited; detection generated |
| MS-T08 | Vendor expiration | Vendor session continues past approved time | Terminated automatically |
| MS-T09 | Backup isolation | User/admin credentials attempt backup repository | Denied |
| MS-T10 | Failover | Enforcement node fails during approved test | Policy and logging remain effective without unacceptable outage |
| MS-T11 | Rollback | New policy causes defined failure | Prior policy restored within recovery objective |
| MS-T12 | OT conduit | Unapproved IT-to-OT protocol attempt | Denied without affecting authorized control traffic |

A blank test case template is provided in [Appendix D](appendices.md#appendix-d---pilot-test-case-template).

## 3.16 Microsegmentation Evidence Package

- Baseline and final communication matrices; asset and service ownership records.
- Current and target architecture diagrams; rule-base exports; object and policy version history.
- Change approvals, exception register, test results, failover and rollback evidence.
- Denied-flow and permitted-flow samples showing identity, device, resource, and policy context.
- Attack-path analysis before and after implementation.
- Vulnerability and reachable-exposure metrics before and after implementation.
- Independent validation report with reproducible test references and unresolved findings.
