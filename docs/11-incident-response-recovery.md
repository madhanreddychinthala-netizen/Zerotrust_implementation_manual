# Chapter 11 - Incident Response and Recovery

[Back to contents](../README.md#contents) | Previous: [Chapter 10](10-measurement.md) | Next: [Chapter 12 - Pilot Validation and Dissemination](12-pilot-validation-and-dissemination.md)

This chapter covers how segmentation and monitoring support an entity's existing incident response plan (for registered entities, the plan maintained under CIP-008). It does not replace that plan.

## 11.1 From Anomaly to Incident

1. The monitor or a sensor detection reports an anomaly.
2. An analyst evaluates it ([4.5](04-internal-network-security-monitoring.md#45-step-4---evaluate-and-decide)) and records the decision.
3. If the activity is unexplained or suspected malicious, the analyst escalates under the incident response plan and keeps the related data ([4.6](04-internal-network-security-monitoring.md#46-step-5---retain-data)).
4. The incident lead decides containment with operations.

## 11.2 Severity Model

| Severity | Criteria | Decision authority |
|---|---|---|
| P1 Critical | Unauthorized activity affecting control functions, protection systems, or multiple ESPs | Incident lead, executive sponsor, and operations |
| P2 High | Confirmed unauthorized access inside an ESP with limited spread; intermediate system compromise | Incident lead with operations and system owner |
| P3 Medium | Unexplained activity under investigation; policy violation with limited impact | Security operations lead |
| P4 Low | Authorized but undocumented activity; documentation correction | Analyst |

## 11.3 Containment Options and Their Operational Checks

| Action | Use when | Check before acting |
|---|---|---|
| Disable the remote access path | Intermediate system or vendor account involved | Alternate local access for operations exists |
| Block a specific flow at a boundary | Unauthorized path crosses a zone boundary | Operations confirms no documented flow is affected (validate the changed rule set) |
| Isolate a corporate or DMZ host | The source is outside the ESP | None on operations; standard IT procedure |
| Isolate an ESP host | Confirmed compromise of an ESP system | Operations and protection engineering approve; manual operating procedures ready |
| Protect backups | Signs of destructive activity | Backup control path separated and verified |

Isolating devices that perform control or protection functions is an operational decision. Automation does not take it.

## 11.4 Recovery Criteria

- Cause found and removed, or contained to an accepted residual risk.
- Affected credentials, keys, and certificates replaced.
- Systems restored from trusted media or verified backups.
- The rule set re-validated with no ERROR findings, and the deployed configuration confirmed to match it.
- The monitor run on fresh data, with remaining anomalies explained.
- Operations and system owners accept the restored state; monitoring stays heightened for an agreed period.

## 11.5 Lessons Learned

Each incident updates the inventory, the flow list, the rule set, the detections, and this playbook's local procedures, through the normal change process.
