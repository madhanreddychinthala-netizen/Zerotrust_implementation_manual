# Chapter 9 - Incident Response, Continuity, and Recovery

[Back to contents](../README.md#contents) | Previous: [Chapter 8](08-vulnerability-reduction-quantification.md) | Next: [Chapter 10 - Pilot Governance, Validation, and National Scaling](10-pilot-validation-scaling.md)

## 9.1 Integrated Incident Lifecycle

Incident response is treated as part of continuous cybersecurity risk management. Govern, Identify, and Protect prepare the organization and reduce impact; Detect, Respond, and Recover discover, contain, eradicate, restore, communicate, and improve. Each incident produces lessons that update the inventory, target profile, segmentation, analytics, playbooks, and training.

## 9.2 Severity Model

| Severity | Criteria | Decision authority | Response objective |
|---|---|---|---|
| P1 Critical | Life safety/public safety impact; widespread ransomware; Tier-0/backup compromise; major essential-service disruption | Incident commander and executive sponsor; operational authority for OT/public safety | Immediate escalation and containment |
| P2 High | Confirmed compromise with limited spread; critical exposed service; privileged account misuse | IR lead with service owner | Rapid containment within defined service objective |
| P3 Medium | Suspicious activity requiring investigation; contained malware; policy violation with limited impact | SOC lead | Same business day or defined on-call objective |
| P4 Low | Informational, unsuccessful, or low-risk event | SOC analyst | Normal queue and trend review |

## 9.3 Standard Containment Actions

| Action | Preconditions | Validation |
|---|---|---|
| Isolate endpoint | Confirmed or high-confidence endpoint compromise; not a protected safety asset unless preapproved | Verify network restriction and continued EDR management |
| Revoke identity sessions | Credential/token compromise or high identity risk | Confirm tokens invalidated and legitimate owner contacted |
| Disable account | Confirmed misuse or inability to secure account; approval based on impact | Confirm alternate operational access where required |
| Block network path | Malicious destination or unauthorized lateral path; service impact reviewed | Verify block and absence of unacceptable collateral impact |
| Restrict segment | Evidence of spread within a zone; continuity plan active | Confirm critical unaffected services remain available |
| Suspend vendor access | Vendor compromise, unsponsored access, or out-of-window activity | Confirm sponsor and alternate support path |
| Protect backups | Ransomware or privileged compromise indicators | Confirm backup control plane and immutable copies remain separate |

## 9.4 Recovery Criteria

- Root cause and persistence mechanisms are removed or contained to an accepted residual risk.
- Compromised credentials, keys, tokens, certificates, and service accounts are reset or replaced.
- Exploited vulnerabilities and misconfigurations are remediated or protected by tested compensating controls.
- Restored systems originate from trusted media or backups and pass malware, configuration, vulnerability, and integrity validation.
- Microsegmentation policies are verified before reconnection; temporary emergency rules are reviewed and expired.
- Telemetry and endpoint protection are active before the asset returns to normal service.
- Service owner accepts functionality and security; monitoring remains elevated for the defined observation period.
- Incident communications, reporting, evidence retention, and lessons learned are complete.

## 9.5 Ransomware Recovery Priority

1. Restore identity, DNS, time, security management, communications, and backup control services through isolated clean administration paths.
2. Restore life-safety/public-safety and essential utility functions according to approved continuity plans.
3. Restore public-facing and mission-service systems using clean application and data tiers.
4. Restore departmental services by recovery tier, validating dependencies and segmentation at each wave.
5. Reconnect user endpoints only after identity reset, endpoint validation, and peer-to-peer restrictions are confirmed.
6. Maintain a separate evidence and eradication track so restoration pressure does not destroy forensic evidence or reintroduce compromise.

## 9.6 Communications Matrix

| Audience | Trigger | Content owner | Minimum content |
|---|---|---|---|
| Executive leadership | P1/P2 or significant service risk | Incident commander | Known impact, decisions needed, actions, uncertainty, next update |
| Service owners | Any incident affecting their service | IR lead | Affected components, containment, validation, restoration needs |
| Employees/users | Credential, device, or service action required | Communications/IT | Clear action, timing, approved channels, phishing warning |
| Public/service users | Material public-facing service impact | Authorized communications officer | Verified service status, alternatives, safety information, next update |
| Legal/privacy/insurance | Potential legal, privacy, contractual, or coverage trigger | Incident commander | Facts, affected data/systems, timeline, preservation actions |
| CISA/law enforcement/regulators | Policy or legal reporting threshold | Authorized official | Required facts and indicators without unsupported conclusions |
| Partners/vendors | Shared service or supply-chain impact | Vendor manager | Required containment, evidence, access changes, coordination |
