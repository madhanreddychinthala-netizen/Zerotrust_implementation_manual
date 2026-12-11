# Chapter 1 - Purpose, Scope, Design Principles, and Governance

[Back to contents](../README.md#contents) | Next: [Chapter 2 - Utility Reference Architecture](02-reference-architecture.md)

## 1.1 Purpose

This playbook gives an electric utility a repeatable way to:

1. divide the networks that support grid operations into zones with explicit, owned, reviewable communication rules (segmentation);
2. write those rules as plain-text policy that can be tested before deployment (policy-as-code);
3. monitor communication inside Electronic Security Perimeters for activity that departs from the documented rules (internal network security monitoring, or INSM); and
4. keep the evidence needed to show how each of these was done.

The aim is localized containment: compromise of one workstation, server, vendor connection, or site should not provide a path to unrelated control systems, and unexpected internal communication should be noticed and evaluated rather than missed.

## 1.2 Scope

In scope:

- Control center and backup control center networks, including energy management (EMS), SCADA front-end processors, historians, operator consoles, and supporting directory and time services.
- Substation networks, including RTUs, gateways, protective relays, and local engineering access.
- Electronic access control or monitoring systems (EACMS), including intermediate systems used for interactive remote access, and physical access control systems (PACS).
- The IT/OT demilitarized zone, corporate IT connections to it, backup and recovery systems, and monitoring infrastructure.
- Vendor and third-party access to any of the above.

Out of scope unless separately authorized by the system owner and operations: testing that could affect protection or control functions on energized equipment, changes that bypass safety interlocks, and automated blocking of operational traffic.

This playbook does not use machine learning. Detection is deterministic: it compares observed activity with the inventory, the documented flow list, and the rule set, so every alert can be traced to a specific entry.

## 1.3 Design Principles

| ID | Principle | Operational meaning |
|---|---|---|
| DP-01 | Never trust solely because of network location | Access is decided from the identity of the source, the destination, and the service, not from being "inside". |
| DP-02 | Document before you enforce | Every permitted communication is first written down as a required flow with an owner and a reason. |
| DP-03 | Default deny and explicit allow | Undocumented communication is blocked at zone boundaries and reported inside them. |
| DP-04 | Test policy before deployment | Proposed rules are checked against the documented flows by the validation harness before any change window. |
| DP-05 | Assume breach and contain locally | Rules minimize reachable paths so that a compromise in one zone does not reach control functions elsewhere. |
| DP-06 | Monitor inside the perimeter | Traffic inside ESPs is observed and compared with the documented baseline, not only traffic at the boundary. |
| DP-07 | Human decisions for operational systems | Containment that could affect grid operations is decided by people with operational authority, not by automation. |
| DP-08 | Vendor-neutral and interoperable | Policy intent is kept separate from firewall syntax, so the method works with existing equipment. |
| DP-09 | Safety and availability first | Changes to operational networks are staged, tested, reversible, and scheduled with operations. |
| DP-10 | Evidence-ready operation | Every control has an owner, a test, an evidence source, a review date, and an exception process. |

## 1.4 Governance Model

| Role | Primary accountability | Required decisions/evidence |
|---|---|---|
| Executive sponsor | Risk acceptance, funding, authority across IT and operations | Approved scope, accepted residual risks, periodic status review |
| CIP senior manager / compliance lead | Alignment with the entity's CIP program | Confirmation of applicable systems, documentation format, and evidence retention |
| Security architect | Zones, flow list, policy standards, exception review | Approved zone model, flow list, design decisions |
| Network engineering lead | Enforcement points, routing, high availability, rollback | Rule sets, change records, failover tests |
| SCADA/EMS and protection engineering | Validation of operational flows and safe testing | Signed-off operational flows, test windows, safety constraints |
| Security operations | Monitoring, evaluation, escalation | Data feed rationale, anomaly records, evaluation outcomes |
| System and service owners | Approval of each required flow | Flow ownership and review |
| Independent validator | Testing that controls work as documented | Test plan, findings, reproducible evidence |

## 1.5 Risk Acceptance and Exception Control

**GOV-EX-01 - Documented exception.** Any deviation from default deny, documented flows, or monitoring coverage SHALL identify the operational need, affected assets, compensating controls, owner, approval authority, creation date, expiration date, and review frequency.

**GOV-EX-02 - Time limit.** Routine exceptions SHALL expire within 90 days unless reapproved. Emergency exceptions SHALL expire at the end of the emergency or within 72 hours, whichever occurs first. In policy-as-code, a temporary rule carries an **expires** date, and the validation harness reports it once that date passes (finding ZV-009).

**GOV-EX-03 - Review.** The exception register SHALL be reviewed monthly, because unmanaged exceptions recreate the lateral paths that segmentation removes.

An exception request template is provided in [Appendix D](appendices.md#appendix-d---exception-request-template).
