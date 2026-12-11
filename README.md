# Zero Trust Segmentation and Internal Network Security Monitoring for Electric Utilities

### An open playbook, policy-as-code library, and validation test harness aligned to NERC CIP-015-1

**Author:** Madhan Mohan Reddy Chinthala
**Version:** 1.0

This repository gives electric utilities a vendor-neutral, reusable method to segment the networks that support Bulk Electric System operations, document which communications are allowed, test a firewall or segmentation rule set against that documentation before it is deployed, and monitor internal (east-west) traffic for deviations from it, in a way that is aligned with NERC Reliability Standard CIP-015-1, *Internal Network Security Monitoring*.

It contains four parts:

| Part | What it is | Where |
|---|---|---|
| Playbook | Step-by-step implementation guidance for segmentation and internal network security monitoring in utility environments | [docs/](docs/) |
| Small-utility edition | A reduced path for utilities with small staffs and limited budgets | [docs/07-small-utility-edition.md](docs/07-small-utility-edition.md) |
| Policy-as-code library and validation harness | A plain-text rule format and the **ztval** tool, which checks a proposed rule set against the documented flow list and checks observed traffic against the same baseline | [ztval/](ztval/), [docs/08-policy-as-code-and-validation.md](docs/08-policy-as-code-and-validation.md) |
| Worked example | A fully synthetic utility network with a flawed draft rule set, the harness findings, the corrected rule set, and sample traffic | [examples/synthetic-utility/](examples/synthetic-utility/) |

> **Status and limitations**
> - This is a technical method and toolset. It does not report results from any production deployment, and it does not state or predict quantitative outcomes.
> - It is not a NERC compliance program and is not endorsed by NERC, FERC, or any Regional Entity. It explains how its practices relate to CIP-015-1; each Responsible Entity determines its own compliance approach with its compliance staff and Regional Entity.
> - The example network is fictional. No employer data, real network diagrams, real addresses, production configurations, or credentials are included.
> - Detection in this playbook is deterministic (inventory, documented flows, and rules). It uses no machine learning.

## Quick start

Requires Python 3.11 or later. No third-party packages are needed.

```bash
git clone https://github.com/madhanreddychinthala-netizen/Zerotrust_implementation_manual.git
cd Zerotrust_implementation_manual

# Check the flawed draft rule set (fails with 6 errors and 7 warnings)
python -m ztval validate \
  --inventory examples/synthetic-utility/inventory.toml \
  --flows     examples/synthetic-utility/flows.toml \
  --rules     examples/synthetic-utility/rules-draft.toml \
  --as-of 2026-12-11

# Check the corrected rule set (passes)
python -m ztval validate \
  --inventory examples/synthetic-utility/inventory.toml \
  --flows     examples/synthetic-utility/flows.toml \
  --rules     examples/synthetic-utility/rules-remediated.toml \
  --as-of 2026-12-11

# Compare observed traffic with the documented baseline
python -m ztval monitor \
  --inventory examples/synthetic-utility/inventory.toml \
  --flows     examples/synthetic-utility/flows.toml \
  --observed  examples/synthetic-utility/observed-connections.csv

# Run the test suite
python -m unittest discover -s tests -v
```

The full walk-through, with output, is in [Chapter 8](docs/08-policy-as-code-and-validation.md#87-worked-example).

## Contents

| | Section |
|---|---|
| 1 | [Purpose, Scope, Design Principles, and Governance](docs/01-purpose-scope-governance.md) |
| 2 | [Utility Reference Architecture](docs/02-reference-architecture.md) |
| 3 | [Segmentation Implementation Protocol](docs/03-microsegmentation-protocol.md) |
| 4 | [Internal Network Security Monitoring Protocol](docs/04-internal-network-security-monitoring.md) |
| 5 | [Alignment with NERC CIP-015-1](docs/05-cip-015-mapping.md) |
| 6 | [Deployment Guide](docs/06-deployment-guide.md) |
| 7 | [Small-Utility Edition](docs/07-small-utility-edition.md) |
| 8 | [Policy-as-Code and the Validation Harness](docs/08-policy-as-code-and-validation.md) |
| 9 | [Validation Checklists](docs/09-validation-checklists.md) |
| 10 | [Measurement Method](docs/10-measurement.md) |
| 11 | [Incident Response and Recovery](docs/11-incident-response-recovery.md) |
| 12 | [Pilot Validation and Dissemination](docs/12-pilot-validation-and-dissemination.md) |
| A-F | [Templates, Schemas, and Glossary](docs/appendices.md) |
| G | [References](docs/references.md) |

## Reference architecture

```mermaid
flowchart TB
    CORP["<b>Corporate IT</b><br/>business users | directory | email"]
    DMZ["<b>IT/OT DMZ</b><br/>historian replica | patch staging"]
    EACMS["<b>Intermediate system (EACMS)</b><br/>jump host | MFA | session recording"]
    CC["<b>Control center ESP</b><br/>EMS | SCADA front end | historian | operator consoles"]
    SUB["<b>Substation ESPs</b><br/>RTUs and gateways | protective relays"]
    MON["<b>Monitoring</b><br/>INSM sensors and collectors | protected log store"]
    CORP -- "read replica only" --> DMZ
    CORP -- "administrators reach the jump host only" --> EACMS
    EACMS -- "interactive remote access" --> CC
    CC -- "one-way push" --> DMZ
    CC -- "DNP3 / IEC 61850 polling" --> SUB
    CC -. "logs and network data feeds" .-> MON
    SUB -. "logs and network data feeds" .-> MON
```

Every arrow is a documented, owned, reviewable flow. Everything else is denied and, inside an Electronic Security Perimeter (ESP), monitored. See [Chapter 2](docs/02-reference-architecture.md).

## Scope

The playbook is written for electric utilities: Transmission Owners and Operators, Generator Owners and Operators, Balancing Authorities, Distribution Providers, and the control centers and substations that support them. Its CIP-015-1 alignment applies to high impact BES Cyber Systems and medium impact BES Cyber Systems with External Routable Connectivity. Smaller utilities without such systems can use the same method voluntarily; the [small-utility edition](docs/07-small-utility-edition.md) is written for them.

## License

- Documentation (everything under docs/, this README, and the example data): [Creative Commons Attribution 4.0 International](LICENSE) (CC BY 4.0).
- Code (ztval/, tests/, .github/): [Apache License 2.0](LICENSE-CODE).

You may use, adapt, and redistribute both, including commercially, with attribution.

## How to cite

See [CITATION.cff](CITATION.cff), or use GitHub's "Cite this repository" button. Versioned releases are listed in the [changelog](CHANGELOG.md).

## Feedback

Corrections, questions, and implementation experience are welcome through GitHub Issues.
