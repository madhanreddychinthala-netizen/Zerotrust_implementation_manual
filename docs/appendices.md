# Appendices A-F - Templates, Schemas, and Glossary

[Back to contents](../README.md#contents) | Previous: [Chapter 12](12-pilot-validation-and-dissemination.md) | Next: [References](references.md)

- [Appendix A - Inventory Fields](#appendix-a---inventory-fields)
- [Appendix B - INSM Data Feed Record](#appendix-b---insm-data-feed-record)
- [Appendix C - Test Case Template](#appendix-c---test-case-template)
- [Appendix D - Exception Request Template](#appendix-d---exception-request-template)
- [Appendix E - Anomaly Evaluation Record](#appendix-e---anomaly-evaluation-record)
- [Appendix F - Glossary](#appendix-f---glossary)

## Appendix A - Inventory Fields

The fields used by the harness are marked with an asterisk; the rest are recommended for the entity's own records.

| Field | Definition |
|---|---|
| zone.id * | Unique zone identifier |
| zone.cidrs * | Address ranges belonging to the zone |
| zone.esp * | Whether the zone is inside an Electronic Security Perimeter |
| zone.kind * | general, eacms, pacs, or monitoring |
| zone.impact | high, medium, low, or none (from the entity's categorization) |
| asset.id * | Unique asset identifier (must not equal a zone id) |
| asset.zone * | Zone the asset belongs to |
| asset.ip * | Address used to match observed traffic |
| asset.role | Function of the asset |
| asset owner | Business and technical owner |
| asset criticality | Importance to operations |
| asset recovery tier | Restoration priority |
| asset vendor support | Vendor and support access method |
| service.id * | Unique service identifier |
| service.protocol * / port * | Transport protocol and port |
| service.interactive * | Interactive remote access service (SSH, RDP, and similar) |
| service.industrial * | Control-system protocol (DNP3, IEC 61850 MMS, Modbus, and similar) |

## Appendix B - INSM Data Feed Record

| Field | Entry |
|---|---|
| ESP / zone | |
| Collection point (SPAN, TAP, flow export) | |
| Segments and devices visible | |
| Risk-based rationale | |
| Known blind spots | |
| Plan or accepted risk for each blind spot | |
| Sensor / collector and its health monitoring | |
| Export format and schedule for the monitor | |
| Owner and review date | |

## Appendix C - Test Case Template

| Field | Entry |
|---|---|
| Test ID | |
| Requirement or control | |
| Objective | |
| Scope / assets | |
| Preconditions and operational approval | |
| Safety constraints | |
| Steps | |
| Expected result | |
| Actual result | |
| Evidence link | |
| Pass / fail | |
| Finding and severity | |
| Remediation owner and date | |
| Independent reviewer and date | |

## Appendix D - Exception Request Template

| Field | Entry |
|---|---|
| Exception ID | |
| Requested by / owner | |
| Requirement or rule affected | |
| Assets / flows | |
| Operational need | |
| Risk introduced | |
| Compensating controls | |
| Monitoring | |
| Approval authority | |
| Start date | |
| Expiration date (also set as **expires** on the rule) | |
| Review frequency | |
| Closure evidence | |

## Appendix E - Anomaly Evaluation Record

| Field | Entry |
|---|---|
| Anomaly ID and code (for example ZM-006) | |
| Detected at (time) | |
| Source, destination, service, count, first and last seen | |
| Analyst | |
| Owner contacted and response | |
| Decision: authorized (update flow list) / misconfiguration (correct) / escalate | |
| Actions taken and times | |
| Incident reference, if escalated | |
| Related data retained until | |
| Closed at (time) | |

## Appendix F - Glossary

| Term | Meaning in this playbook |
|---|---|
| BES Cyber System | As defined in the NERC Glossary; categorized by the entity under CIP-002. |
| Electronic Security Perimeter (ESP) | As defined in the NERC Glossary; modeled as a zone with **esp = true**. |
| EACMS | Electronic Access Control or Monitoring Systems, as defined in the NERC Glossary; intermediate systems are modeled as a zone with **kind = "eacms"**. |
| PACS | Physical Access Control Systems, as defined in the NERC Glossary. |
| Intermediate system | The system through which interactive remote access into an ESP must pass. |
| INSM | Internal network security monitoring: monitoring of network activity inside the ESP. |
| Documented flow list | The list of required and prohibited communications, with owners and reasons, used as the baseline for both rules and monitoring. |
| Combination | One (source asset, destination asset, service) triple, the unit the harness evaluates. |
| Excess permitted combination | A combination the rule set allows that no required flow needs. |
| Policy-as-code | Writing intended rules in version-controlled text that can be tested automatically. |
| LCVI | Localized Cyber Vulnerability Index, the optional measurement in [Chapter 10](10-measurement.md). |
