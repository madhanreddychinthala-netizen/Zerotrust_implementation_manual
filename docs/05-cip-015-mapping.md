# Chapter 5 - Alignment with NERC CIP-015-1

[Back to contents](../README.md#contents) | Previous: [Chapter 4](04-internal-network-security-monitoring.md) | Next: [Chapter 6 - Deployment Guide](06-deployment-guide.md)

> **Read this first**
> This chapter explains how the practices in this playbook relate to the requirements of CIP-015-1. It paraphrases the standard; the official text published by NERC governs. It is not legal or compliance advice, it does not establish compliance, and it is not endorsed by NERC, FERC, or any Regional Entity. Responsible Entities should confirm applicability, dates, and evidence expectations with their compliance staff and Regional Entity.

## 5.1 About the Standard

CIP-015-1, *Cyber Security - Internal Network Security Monitoring*, requires Responsible Entities to monitor network activity inside Electronic Security Perimeters. Its stated purpose is to improve the probability of detecting anomalous or unauthorized network activity, to support faster response and recovery.

- FERC approved CIP-015-1 in Order No. 907, issued June 26, 2025 (Docket No. RM24-7-000), effective September 2, 2025. The same order directed NERC to extend INSM to EACMS and PACS outside the ESP.
- Under its implementation plan, CIP-015-1 is phased in, with the first obligations beginning October 1, 2028.
- **CIP-015-2**, developed under NERC Project 2025-02 in response to Order No. 907, was approved by FERC by letter order on August 10, 2026. It extends INSM to the EACMS, PACS, and Protected Cyber Assets associated with applicable BES Cyber Systems (and Shared Cyber Infrastructure), and its implementation plan retires CIP-015-1 when CIP-015-2 takes effect. The method in this playbook is written so that the same steps can be applied to those additional systems ([5.5](#55-preparing-for-cip-015-2)).

## 5.2 Applicability (summary)

CIP-015-1 Requirement R1 applies to high impact BES Cyber Systems and medium impact BES Cyber Systems with External Routable Connectivity, and the networks protected by their Electronic Security Perimeters. The functional entities and exemptions are set out in Section 4 of the standard.

## 5.3 Requirement-by-Requirement Mapping

| CIP-015-1 | What it asks (paraphrased) | Playbook practice | Evidence this playbook produces |
|---|---|---|---|
| **R1** | Implement documented process(es) for INSM of networks protected by the ESPs of applicable systems, to provide methods for detecting and evaluating anomalous network activity. | Chapter 4 as a whole; the documented flow list as the shared baseline for enforcement and monitoring ([3.3](03-microsegmentation-protocol.md#33-step-2---build-the-documented-flow-list), [4.3](04-internal-network-security-monitoring.md#43-step-2---establish-the-baseline)). | Written INSM procedure based on Chapter 4; inventory and flow list; harness configuration. |
| **R1 Part 1.1** | Implement, using a risk-based rationale, network data feed(s) to monitor network activity, including connections, devices, and network communications. | INSM-001 to INSM-003: chosen collection points with a written rationale, coverage table, passive collection. | Data feed rationale and coverage record ([Appendix B](appendices.md#appendix-b---insm-data-feed-record)). |
| **R1 Part 1.2** | Implement one or more methods to detect anomalous network activity using the network data feed(s). | Baseline-deviation detection with the harness monitor (ZM-001 to ZM-006) plus deterministic protocol detections (D-OT, D-NET) in [4.4](04-internal-network-security-monitoring.md#44-step-3---detect-anomalous-activity). | Monitor reports, detection configuration, the flow list used as baseline. |
| **R1 Part 1.3** | Implement one or more methods to evaluate anomalous network activity detected in Part 1.2 to determine further action(s). | INSM-020 to INSM-022: named analyst, recorded evaluation, three defined outcomes, escalation to the incident response plan. | Evaluation records ([Appendix E](appendices.md#appendix-e---anomaly-evaluation-record)); links to incident response records where escalated. |
| **R2** | Implement process(es) to retain INSM data associated with network activity determined to be anomalous, at least until the Part 1.3 action is complete (except during CIP Exceptional Circumstances). | INSM-030. | Retention procedure; collector retention settings; evaluation records showing close dates. |
| **R3** | Implement process(es) to protect INSM data collected under R1 and retained under R2 to mitigate the risks of unauthorized deletion or modification (except during CIP Exceptional Circumstances). | INSM-040. | Access lists, storage configuration, access logs for the log store. |

## 5.4 How Segmentation Supports INSM

CIP-015-1 is a monitoring standard; it does not require segmentation inside an ESP. In practice the two support each other:

- A **documented flow list** gives monitoring a precise definition of normal, which makes anomaly detection (Part 1.2) concrete and evaluation (Part 1.3) faster.
- **Validated rules** at zone boundaries mean that monitoring inside the ESP is not overwhelmed by traffic that should never have reached it.
- The **validation harness** checks that enforcement and the flow list agree before deployment, and the **monitor** checks that observed traffic agrees with the same flow list during operation.

Related CIP standards that the same artifacts support include CIP-005 (Electronic Security Perimeters and Interactive Remote Access through an intermediate system), CIP-007 (security event monitoring), CIP-008 (incident response), and CIP-010 (configuration change management). This playbook does not map those standards in detail.

## 5.5 Preparing for CIP-015-2

Because the method is driven by an inventory and a flow list, extending it to EACMS, PACS, and Protected Cyber Assets outside the ESP means adding those zones and assets to the inventory, documenting their flows, choosing data feed locations for them, and running the same detection, evaluation, retention, and protection steps. The synthetic example already models EACMS and PACS zones.

## 5.6 What This Playbook Does Not Do

- It does not decide which systems are in scope for an entity; that follows the entity's CIP-002 categorization.
- It does not replace an entity's documented CIP processes, which must reflect its own environment.
- It does not provide a sensor product. It works with whichever sensor or flow collector an entity uses, by reading exported connection records.
