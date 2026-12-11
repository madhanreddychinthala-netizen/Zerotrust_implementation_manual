# Chapter 12 - Pilot Validation and Dissemination

[Back to contents](../README.md#contents) | Previous: [Chapter 11](11-incident-response-recovery.md) | Next: [Appendices](appendices.md)

## 12.1 Pilot Selection

A first pilot should be measurable and safe to change. A practical scope is one control center ESP boundary, the intermediate system, the DMZ replication path, and one substation reached over a routed network. Protection and control devices are included only with operations approval and a tested rollback.

## 12.2 Pilot Charter

| Element | Content |
|---|---|
| Problem | The systems and paths addressed |
| Scope and exclusions | Zones, assets, sites; operational limits |
| Baseline | Inventory, flow list, first validation report, first monitor report, coverage record |
| Goals | Set by the utility for its own environment |
| Authority | Change, containment, rollback, and risk acceptance |
| Evidence | Files, reports, and records kept, and where |
| Exit criteria | Readiness gate ([6.4](06-deployment-guide.md#64-production-readiness-gate)) met; open findings recorded |

## 12.3 Independent Validation

- The validator is not the person who built the rule set or the flow list being tested.
- The validator reruns the harness on the same files and confirms the reports match.
- The validator runs the segmentation and monitoring tests ([3.9](03-microsegmentation-protocol.md#39-segmentation-validation-tests), [4.8](04-internal-network-security-monitoring.md#48-validation-tests)).
- The report distinguishes implemented, partially implemented, planned, and not applicable controls.

## 12.4 What This Repository Provides for Others

- The playbook and small-utility edition, under CC BY 4.0.
- The rule, flow, and inventory formats, the **ztval** harness, and its tests, under Apache-2.0.
- A fully synthetic example network, draft and remediated rule sets, and sample traffic.
- Templates for data feed rationale, exception requests, test cases, and anomaly evaluation.
- Versioned releases recorded in the [changelog](../CHANGELOG.md).

## 12.5 Contributing

Issues and pull requests are welcome, in particular: corrections to the CIP-015 mapping, additional synthetic examples, translations of rule sets into specific firewall syntaxes, and connection-record exports from additional sensor platforms. Contributions must not include real network data, addresses, or configurations from any organization.
