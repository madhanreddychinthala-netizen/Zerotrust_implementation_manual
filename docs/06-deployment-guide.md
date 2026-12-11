# Chapter 6 - Deployment Guide

[Back to contents](../README.md#contents) | Previous: [Chapter 5](05-cip-015-mapping.md) | Next: [Chapter 7 - Small-Utility Edition](07-small-utility-edition.md)

## 6.1 Integration Principles

- Keep policy intent separate from vendor syntax. The inventory, flow list, and rule set in text files are the source of truth; firewall objects and rules are translations of them, recorded with their source rule ID.
- Use the same identifiers for assets, flows, rules, anomalies, and evidence across tools, so records can be traced end to end.
- Read monitoring data from the sensor or flow collector already in use, through a connection-record export (CSV with timestamp, source, destination, protocol, and port).
- Keep the files under version control, so every change to a flow or rule has an author, a date, and a reason.
- Integrations use least-privilege accounts, encrypted transport, and change control.

## 6.2 Deployment Phases

| Phase | Typical duration | Activities | Exit artifact |
|---|---|---|---|
| 0 - Authorize | 2-4 weeks | Scope, sponsor, owners, operations and compliance review, test windows | Signed charter |
| 1 - Inventory | 4-8 weeks | Zones, assets, services; passive observation; owner interviews | Inventory file |
| 2 - Document flows | 3-6 weeks | Required and prohibited flows with owners; review undocumented traffic | Approved flow list |
| 3 - Write and validate rules | 2-4 weeks | Rule set in policy-as-code; harness validation until no ERROR findings | Rule set and passing validation report |
| 4 - Deploy monitoring | 2-6 weeks | Data feed locations and rationale; sensors; export of connection records; first monitor runs | Coverage record and first monitor report |
| 5 - Enforce in stages | 4-12 weeks | Change windows per zone, starting with the least operationally sensitive boundary | Change records and test results |
| 6 - Validate | 2-4 weeks | Segmentation and monitoring tests; independent review | Validation report |
| 7 - Operate | Ongoing | Evaluate anomalies; update flow list through change control; review exceptions and rule dates | Periodic review package |

Durations are indicative and depend on the size of the environment, staffing, and outage scheduling.

## 6.3 Using the Harness in the Change Process

1. Engineer edits the rule set (and, if needed, the flow list) in a branch.
2. The harness runs automatically on the proposed change (this repository's [test workflow](../.github/workflows/tests.yml) shows how to run it in GitHub Actions; any build or scheduling system works).
3. The change request attaches the validation report. Any ERROR blocks approval.
4. After deployment, the engineer exports the deployed configuration and confirms it matches the rule set version that was validated.
5. The monitor runs on a schedule against the latest connection export, and new anomalies are routed to an analyst for evaluation.

## 6.4 Production Readiness Gate

| Gate | Required condition |
|---|---|
| Scope | Zones, assets, owners, and applicability confirmed |
| Flow list | Every required flow has an owner and justification; prohibited flows listed |
| Rule set | Validation report shows no ERROR findings; WARNING findings fixed or excepted |
| Remote access | Interactive remote access only through the intermediate system, tested |
| Monitoring | Data feed rationale written; sensors reporting; monitor run without unexplained anomalies |
| Evaluation | Analysts named; evaluation record in use; escalation path to incident response tested |
| Retention and protection | Retention settings and access controls on monitoring data verified |
| Resilience | Failover, rollback, and backup restoration exercised |
| Acceptance | Operations, system owners, and the executive sponsor accept residual risk |
