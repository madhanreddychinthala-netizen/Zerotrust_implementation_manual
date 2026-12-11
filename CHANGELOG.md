# Changelog

## 1.0.0 - unreleased

First versioned release.

- Scope: electric utilities. The playbook covers zone-based segmentation and internal network security monitoring for control center and substation networks, aligned with NERC CIP-015-1, with notes on CIP-015-2.
- Added the policy-as-code formats (inventory, documented flow list, rule set) and the **ztval** harness: **validate** checks a rule set against the flow list; **monitor** compares observed connections with the same baseline. Deterministic; no machine learning; Python standard library only.
- Added a fully synthetic example utility with a draft rule set, a remediated rule set, and sample traffic, plus unit tests and a GitHub Actions workflow.
- Added the CIP-015-1 mapping chapter and the small-utility edition.
- Removed the earlier multi-sector material, the machine-learning detection chapter, quantitative outcome targets, and the federal-initiative alignment chapter.
- Licensing: documentation under CC BY 4.0; code under Apache-2.0.
