# Synthetic Example Utility

**Everything in this folder is fictional.** The utility, its systems, names, and addresses are invented to demonstrate the method. Addresses use private (RFC 1918) ranges, plus one documentation address (203.0.113.50, RFC 5737) in the traffic sample. Nothing here describes any real organization's network.

| File | Contents |
|---|---|
| [inventory.toml](inventory.toml) | Zones (corporate IT, DMZ, intermediate system, monitoring, control center ESP, substation ESPs, backup, PACS), 16 assets, and 11 services |
| [flows.toml](flows.toml) | 15 required flows with owners and reasons, and 6 prohibited flows |
| [rules-draft.toml](rules-draft.toml) | A draft rule set with deliberate, realistic mistakes |
| [rules-remediated.toml](rules-remediated.toml) | The same rule set after the validator's findings were fixed |
| [observed-connections.csv](observed-connections.csv) | One synthetic day of connection records: documented traffic plus six planted anomalies |

The walk-through, with the harness output, is in [Chapter 8, section 8.7](../../docs/08-policy-as-code-and-validation.md#87-worked-example).

```bash
python -m ztval validate --inventory examples/synthetic-utility/inventory.toml \
  --flows examples/synthetic-utility/flows.toml \
  --rules examples/synthetic-utility/rules-draft.toml --as-of 2026-12-11
```

To use the example as a starting point for your own environment, copy the three TOML files and replace the zones, assets, services, flows, and rules with your own.
