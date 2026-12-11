# Chapter 2 - Utility Reference Architecture

[Back to contents](../README.md#contents) | Previous: [Chapter 1](01-purpose-scope-governance.md) | Next: [Chapter 3 - Segmentation Implementation Protocol](03-microsegmentation-protocol.md)

## 2.1 Reference Environment

The reference environment is an electric utility with one or more control centers, a set of substations, a corporate IT network, and third-party support. It typically has a mixture of modern and legacy equipment, field devices that cannot run security agents, long equipment lifecycles, and limited maintenance windows. The playbook therefore relies on network enforcement points (firewalls, routers with access lists, managed switches) and passive network monitoring, and does not assume agents can be installed on control-system devices.

Terms such as Electronic Security Perimeter (ESP), Electronic Access Point (EAP), External Routable Connectivity (ERC), Interactive Remote Access, intermediate system, EACMS, PACS, and Protected Cyber Asset (PCA) are used in the sense of the NERC *Glossary of Terms Used in NERC Reliability Standards*. Each entity applies its own CIP-002 categorization; this chapter describes a design pattern, not a categorization.

## 2.2 Standard Zones

| Zone | Typical contents | Default rule |
|---|---|---|
| Corporate IT | Business workstations, email, corporate directory | No connections into any ESP. Administrators reach only the intermediate system. |
| IT/OT DMZ | Historian replica, patch and antivirus staging, file transfer | Receives data pushed out of the ESP. Never initiates connections into the ESP. |
| Intermediate system (EACMS) | Jump hosts with multi-factor authentication and session recording | The only path for interactive remote access into an ESP. |
| Monitoring | INSM sensors, collectors, protected log store | Receives logs and network data feeds. Management access through the intermediate system only. |
| Control center ESP | EMS, SCADA front-end processors, historian, operator consoles, ESP directory and time | Only documented service-to-service flows. No internet access. |
| Substation ESP | RTUs and gateways, protective relays, local HMI | Only documented polling and engineering flows from the control center and local devices. |
| Backup and recovery | Backup servers and immutable copies | Separate credentials and management path. Receives backups. Restores only under change control. |
| PACS | Badge controllers and their servers | No connections into ESPs. Logs to monitoring. |
| Quarantine | Isolated devices pending investigation | No access to production zones. |

## 2.3 Logical Components

| Component | Function |
|---|---|
| Zone and asset inventory | The authoritative list of zones, address ranges, assets, owners, and services ([Appendix A](appendices.md#appendix-a---inventory-fields)). |
| Documented flow list | Every required communication with an owner and reason, plus explicitly prohibited communications. This is the baseline for both enforcement and monitoring. |
| Policy-as-code rule set | The intended rules in a vendor-neutral text format ([Chapter 8](08-policy-as-code-and-validation.md)). |
| Validation harness | The **ztval** tool, which checks the rule set against the flow list before deployment and checks observed traffic against the flow list during operation. |
| Enforcement points | Firewalls at Electronic Access Points, routers and switches with access lists, and host firewalls where supported. |
| Network data feeds | SPAN or TAP sensors and flow exports from inside each ESP, chosen on a documented risk-based rationale ([Chapter 4](04-internal-network-security-monitoring.md)). |
| Evidence repository | Access-controlled storage for inventories, flow lists, rule versions, validation reports, anomaly records, and evaluation outcomes. |

## 2.4 Minimum Technical Prerequisites

- An asset inventory for each zone in scope, or a plan to build one using passive discovery and owner interviews.
- At least one enforcement point at each ESP boundary, with change management and rollback.
- An intermediate system for interactive remote access, with multi-factor authentication.
- A location inside each ESP where a network data feed can be collected without affecting operations.
- Time synchronization across enforcement points, sensors, and collectors.
- Named owners for operational systems who can approve or reject each flow.
- An escalation path to the entity's incident response plan.

## 2.5 Deployment Archetypes

| Archetype | Typical environment | Approach |
|---|---|---|
| A - Small utility | One control room or a shared/hosted SCADA system, a few substations, IT and OT supported by a small team | The [small-utility edition](07-small-utility-edition.md): a small number of zones, one sensor per ESP, flow list maintained in the text files in this repository. |
| B - Mid-size utility | A primary and backup control center, tens of substations, separate IT and OT teams | Full zone model, sensors at each control center ESP and aggregation points for substations, rule sets validated in the change process. |
| C - Large or multi-entity utility | Multiple control centers, many substations, generation, shared services | Zone model per site, central policy repository, validation in an automated pipeline, independent periodic validation. |

The archetypes are planning aids. Each utility chooses its scope based on its own categorization, risk, staffing, and ability to test safely.
