# Chapter 7 - Small-Utility Edition

[Back to contents](../README.md#contents) | Previous: [Chapter 6](06-deployment-guide.md) | Next: [Chapter 8 - Policy-as-Code and the Validation Harness](08-policy-as-code-and-validation.md)

This edition is for utilities such as municipal systems, cooperatives, and small generators, where one or two people may support both IT and operations, and where budgets do not allow large monitoring platforms. Some of these utilities have high or medium impact BES Cyber Systems and are subject to CIP-015-1; many do not, and can apply the same practices voluntarily. The method is the same as the full playbook; the scope and tooling are smaller.

## 7.1 What You Need

- A spreadsheet or text editor, and Python 3.11 or later to run the harness (free; no other software required).
- At least one firewall between corporate IT and operational systems that can enforce allow lists.
- One switch port that can mirror traffic (SPAN), or one network TAP, inside the operational network, plus a sensor or flow collector that can export connection records. Several open-source network monitoring tools can produce this kind of export.
- A way to reach operational systems remotely with multi-factor authentication, such as a single jump host.
- Time from an engineer to build the first inventory and flow list, and from operations staff to confirm the flows.

## 7.2 The Six-Zone Minimum

| Zone | What goes in it |
|---|---|
| Corporate IT | Business workstations, email |
| DMZ | Data replica or file transfer between IT and operations |
| Jump host | The one system used for remote administration |
| Operations (ESP if applicable) | SCADA, HMIs, historian, and the devices they talk to |
| Monitoring | Sensor and log collection |
| Backup | Backup copies, with separate credentials |

Add a separate zone for substations or field devices when they are reached over a routed network.

## 7.3 Ten Steps

1. **List your operational systems.** Copy [examples/synthetic-utility/inventory.toml](../examples/synthetic-utility/inventory.toml) and replace the example zones and assets with your own. Start with the systems that matter most to operations.
2. **Write down what must talk to what.** Copy [flows.toml](../examples/synthetic-utility/flows.toml) and list each required communication with an owner and a reason. Ask the vendor of each system for its required ports.
3. **Write down what must never happen.** At minimum: corporate IT into operations, the DMZ into operations, operations out to corporate IT or the internet.
4. **Write the rules.** Copy [rules-remediated.toml](../examples/synthetic-utility/rules-remediated.toml) as a starting pattern. Default deny. One rule per documented flow. No "any" rules.
5. **Run the harness.** Fix every ERROR. For each WARNING, fix it or write down why it is accepted.
6. **Put remote access through one door.** All remote administration and vendor access goes through the jump host with multi-factor authentication. The harness reports any rule that bypasses it.
7. **Apply the rules in a maintenance window**, with operations present and the old configuration saved for rollback.
8. **Turn on one sensor** inside the operational network and export a day of connection records.
9. **Run the monitor.** For each anomaly, ask the owner whether it is expected. Update the flow list if it is; investigate if it is not.
10. **Repeat monthly.** Rerun the monitor on fresh data, rerun the validator after any rule change, and review temporary rules and review dates.

## 7.4 What to Skip at First

- Agent-based controls on field devices.
- Protocol-specific detections beyond the baseline comparison.
- Automated response of any kind on operational networks.
- Formal metrics programs. Keep the validation and monitor reports instead; they are the record.

## 7.5 Getting Help

Utilities that are members of an information-sharing organization or a trade association can raise questions there. Questions about this method and the harness can be raised through GitHub Issues in this repository.
