# Chapter 10 - Measurement Method

[Back to contents](../README.md#contents) | Previous: [Chapter 9](09-validation-checklists.md) | Next: [Chapter 11 - Incident Response and Recovery](11-incident-response-recovery.md)

This chapter describes how a utility can measure its own exposure before and after applying the playbook. It sets no targets and makes no prediction of results; each utility measures its own baseline and decides its own goals.

## 10.1 Measures Produced by the Harness

These come directly from **ztval validate** and **ztval monitor** and can be reproduced by anyone with the same files.

| Measure | Source | Meaning |
|---|---|---|
| Required combinations permitted | validate | Documented operational communication the rule set allows (should equal the total) |
| Prohibited combinations blocked | validate | Explicitly forbidden communication the rule set blocks (should equal the total) |
| Excess permitted combinations | validate | Communication the rule set allows that no documented flow requires |
| Excess into an ESP over interactive or industrial services | validate | The most sensitive part of the excess |
| Rule-hygiene findings | validate | Rules without owners, review dates, or valid expiry; unreachable and "any" rules |
| Unique connections within baseline | monitor | Observed communication that matches the flow list |
| Anomalies by code and severity | monitor | Observed communication outside the inventory or flow list |

## 10.2 Localized Cyber Vulnerability Index (LCVI)

The LCVI is an optional, author-defined way to combine findings into one number for a defined boundary (a site, a zone, or an ESP). It is not an industry standard and must always be reported with its components.

For each finding or attack path *i* inside the boundary, score five factors:

```text
Weighted_Exposure_i = Criticality_i x Exploitability_i x Reachability_i x Propagation_i x Control_Gap_i
```

| Factor | Scale | Evidence |
|---|---|---|
| Criticality | 1 low, 2 moderate, 3 high, 4 critical to operations | Owner and operations input |
| Exploitability | 1 no known path to 4 readily reproducible | Vulnerability data, test result |
| Reachability | 0 blocked, 1 restricted, 2 indirectly reachable, 3 broadly reachable | Validation report (excess permitted combinations) |
| Propagation | 1 isolated to 4 enables broad lateral movement | Flow list and rule analysis |
| Control gap | 0 effective verified control to 1 absent or ineffective | Test result |

Normalize against the largest possible score for the same set of findings, so the index stays between 0 and 100:

```text
Max_Weighted_Exposure = N x (4 x 4 x 3 x 4 x 1) = N x 192     (N = number of findings scored)
LCVI = 100 x Sum(Weighted_Exposure_i) / Max_Weighted_Exposure
```

Compare a before and after value only when the boundary, the list of findings, and the scoring rules are the same, or when every change is documented.

## 10.3 Reporting Rules

- Report absolute values next to any percentage.
- Keep the same scope, inputs, and dates before and after, or document every difference.
- Do not drop unresolved findings from the count; record accepted risk separately.
- Report limitations, including monitoring blind spots and any service impact from the work.
- Have an independent reviewer reproduce a sample of results from the same files.

## 10.4 Scorecard Template

| Measure | Baseline | After | Notes |
|---|---|---|---|
| Required combinations permitted / total | | | |
| Prohibited combinations blocked / total | | | |
| Excess permitted combinations | | | |
| Excess into ESP (interactive or industrial) | | | |
| Open ERROR findings | | | |
| Open WARNING findings (not excepted) | | | |
| Monitor anomalies, HIGH | | | |
| Monitor anomalies, MEDIUM | | | |
| Monitoring coverage gaps recorded | | | |
| LCVI (optional, with components) | | | |
