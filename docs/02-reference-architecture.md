# Chapter 2 - Critical-Infrastructure Reference Architecture and Deployment Assumptions

[Back to contents](../README.md#contents) | Previous: [Chapter 1](01-purpose-scope-governance.md) | Next: [Chapter 3 - Microsegmentation Implementation Protocol](03-microsegmentation-protocol.md)

## 2.1 Reference Environment

The reference environment assumes a critical-infrastructure organization has a mixture of modern and legacy technology, limited or specialized staffing, third-party support, shared services, internet-facing applications, remote users, and business or operational requirements spanning multiple service groups and sites. The framework therefore establishes a logical security plane that can be implemented through existing network devices, virtual firewalls, host agents, identity systems, and cloud controls without requiring immediate wholesale replacement.

## 2.2 Standard Trust Zones

| Zone | Name | Typical contents | Default rule |
|---|---|---|---|
| Z00 | Untrusted/Internet | External users and systems | No inbound access except published services through approved edge controls |
| Z10 | Public Services DMZ | Web, API, email relay, public portals | No direct access to user or sensitive database zones; only application-specific flows |
| Z20 | Enterprise User | Managed employee workstations | No peer-to-peer administrative protocols; limited access by role |
| Z21 | Contractor/Partner | Third-party managed devices or federated users | Time-bound, application-specific access through ZTNA/PAM |
| Z30 | Application Services | Internal applications and middleware | Service-to-service allowlists; no broad subnet trust |
| Z31 | Data Services | Databases, file repositories, records | Only approved application identities and administrative jump paths |
| Z40 | Identity and Core Services | Directory, DNS, PKI, time, authentication | Highly restricted; dedicated admin tier; enhanced monitoring |
| Z50 | Security and Management | Firewall management, SIEM, EDR, vulnerability tools | Administrative access through hardened jump hosts and PAM |
| Z60 | Public Safety | CAD/RMS interfaces, emergency-support systems | Dedicated boundaries, strict vendor access, availability-first change control |
| Z70 | Utilities/OT | Water, wastewater, traffic, building automation | Conduits through inspected gateways; no direct internet or user-zone access |
| Z80 | Backup and Recovery | Backup repositories, immutable storage, recovery services | Separate credentials, management paths, and replication controls |
| Z90 | Quarantine/Deception | Isolated noncompliant or suspicious assets | No production access; investigation and remediation only |

## 2.3 Logical Components

| Component | Function |
|---|---|
| Policy engine | Evaluates identity, device posture, resource sensitivity, threat context, time, location, and behavior to reach an access decision. |
| Policy administrator | Translates decisions into session establishment, certificates/tokens, or enforcement instructions. |
| Policy enforcement point | Firewall, gateway, proxy, host agent, service mesh, NAC, cloud control, or application component that permits, limits, or terminates a session. |
| Identity source | Directory, identity provider, MFA, PKI, privileged access system, and authoritative HR/vendor data. |
| Device posture source | EDR, mobile device management, patch status, vulnerability state, encryption status, and configuration compliance. |
| Telemetry and analytics | SIEM, NDR, EDR, application logs, cloud logs, threat intelligence, UEBA, graph analysis, and case management. |
| Automation and orchestration | SOAR and approved scripts that enrich events, open cases, isolate assets, disable sessions, modify enforcement, and collect evidence. |
| Evidence repository | Immutable or access-controlled store for baselines, configurations, tests, approvals, cases, metrics, and validation results. |

## 2.4 Minimum Technical Prerequisites

- Authoritative asset inventory or a documented plan to create one through passive discovery and approved active scanning.
- Central identity source with MFA capability; privileged accounts separated from normal user accounts.
- Enforcement capability at key boundaries, including edge, data center, management, backup, and OT/public safety conduits.
- Centralized time synchronization and log collection from identity, firewall, endpoint, server, cloud, and critical applications.
- Change-management, rollback, backup, and failover procedures appropriate to the service criticality.
- Named service owners who can validate legitimate communication and approve denial of unnecessary traffic.
- An incident escalation path with authority to isolate systems when predefined evidence thresholds are met.

## 2.5 Deployment Archetypes

| Archetype | Indicative environment | Implementation approach | Initial duration |
|---|---|---|---|
| A - Resource-constrained critical-infrastructure organization | Fewer than approximately 1,000 managed assets; limited security staff | Cloud-managed identity and EDR, virtual/managed firewall segmentation, managed SIEM/SOC, prioritized critical services | 8-16 weeks for baseline and first protected service |
| B - Mid-size critical-infrastructure organization | Approximately 1,000-10,000 assets; multiple departments/sites | Central policy management, multiple enforcement zones, NAC/ZTNA, integrated SIEM/SOAR, dedicated pilot team | 16-32 weeks for multi-service pilot |
| C - Large or complex critical-infrastructure organization | More than approximately 10,000 assets or significant public safety/OT systems | Federated policy, multiple data centers/clouds, dedicated OT conduits, high availability, continuous validation, independent assessment | 9-18 months in controlled waves |

The asset ranges are planning aids, not eligibility thresholds. An organization SHALL select scope based on service criticality, risk, dependencies, staffing, operational constraints, and the ability to test safely.
