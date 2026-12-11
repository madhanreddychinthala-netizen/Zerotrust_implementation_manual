"""Unit tests for ztval. Run with:  python -m unittest discover -s tests -v"""

import datetime as dt
import json
import os
import sys
import tempfile
import textwrap
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from ztval.cli import main  # noqa: E402
from ztval.model import ModelError, load_flows, load_inventory, load_rules  # noqa: E402
from ztval.monitor import monitor, read_observations  # noqa: E402
from ztval.validate import validate  # noqa: E402

EX = ROOT / "examples" / "synthetic-utility"
AS_OF = dt.date(2026, 12, 11)

MINI_INVENTORY = """
[meta]
name = "mini"
[[zone]]
id = "IT"
name = "IT"
cidrs = ["10.1.0.0/24"]
[[zone]]
id = "JUMP"
name = "Jump"
cidrs = ["10.2.0.0/24"]
kind = "eacms"
[[zone]]
id = "ESP"
name = "ESP"
cidrs = ["10.3.0.0/24"]
esp = true
impact = "high"
[[asset]]
id = "it1"
zone = "IT"
ip = "10.1.0.1"
[[asset]]
id = "jump1"
zone = "JUMP"
ip = "10.2.0.1"
[[asset]]
id = "plc1"
zone = "ESP"
ip = "10.3.0.1"
[[asset]]
id = "hmi1"
zone = "ESP"
ip = "10.3.0.2"
[[service]]
id = "ssh"
protocol = "tcp"
port = 22
interactive = true
[[service]]
id = "dnp3"
protocol = "tcp"
port = 20000
industrial = true
"""

MINI_FLOWS = """
[[flow]]
id = "F-1"
source = "hmi1"
destination = "plc1"
service = "dnp3"
disposition = "required"
[[flow]]
id = "F-2"
source = "jump1"
destination = "hmi1"
service = "ssh"
disposition = "required"
[[flow]]
id = "P-1"
source = "IT"
destination = "ESP"
service = "any"
disposition = "prohibited"
"""

GOOD_RULES = """
[policy]
default_action = "deny"
[[rule]]
id = "R-1"
source = "hmi1"
destination = "plc1"
service = "dnp3"
action = "allow"
owner = "ops"
justification = "F-1"
review_date = 2027-01-31
[[rule]]
id = "R-2"
source = "jump1"
destination = "hmi1"
service = "ssh"
action = "allow"
owner = "it"
justification = "F-2"
review_date = 2027-01-31
"""


class MiniCase(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)
        self.inv_path = self._write("inv.toml", MINI_INVENTORY)
        self.flows_path = self._write("flows.toml", MINI_FLOWS)
        self.inv = load_inventory(self.inv_path)
        self.flows = load_flows(self.flows_path, self.inv)

    def tearDown(self):
        self.tmp.cleanup()

    def _write(self, name, text):
        path = self.dir / name
        path.write_text(textwrap.dedent(text))
        return path

    def run_rules(self, text):
        default, rules = load_rules(self._write("rules.toml", text))
        return validate(self.inv, self.flows, default, rules, AS_OF)

    def codes(self, report):
        return sorted({f.code for f in report.findings})


class ValidateTests(MiniCase):
    def test_clean_rule_set_passes(self):
        report = self.run_rules(GOOD_RULES)
        self.assertEqual(report.findings, [])
        self.assertEqual(report.metrics["required_permitted"], 2)
        self.assertEqual(report.metrics["prohibited_blocked"], report.metrics["prohibited_combinations"])

    def test_default_allow_is_an_error_and_exposes_prohibited_flows(self):
        report = self.run_rules(GOOD_RULES.replace('default_action = "deny"', 'default_action = "allow"'))
        self.assertIn("ZV-001", self.codes(report))
        self.assertIn("ZV-004", self.codes(report))

    def test_missing_required_rule(self):
        report = self.run_rules(GOOD_RULES.split('[[rule]]\nid = "R-2"')[0])
        self.assertEqual(self.codes(report), ["ZV-003"])

    def test_unknown_reference(self):
        report = self.run_rules(GOOD_RULES + '\n[[rule]]\nid = "R-9"\nsource = "nope"\n'
                                'destination = "plc1"\nservice = "dnp3"\naction = "deny"\n')
        self.assertIn("ZV-002", self.codes(report))

    def test_interactive_access_bypassing_intermediate_system(self):
        report = self.run_rules(GOOD_RULES + textwrap.dedent("""
            [[rule]]
            id = "R-3"
            source = "it1"
            destination = "hmi1"
            service = "ssh"
            action = "allow"
            owner = "vendor"
            justification = "support"
            review_date = 2027-01-31
            """))
        self.assertIn("ZV-005", self.codes(report))
        self.assertIn("ZV-004", self.codes(report))

    def test_hygiene_warnings(self):
        report = self.run_rules(GOOD_RULES + textwrap.dedent("""
            [[rule]]
            id = "R-4"
            source = "any"
            destination = "plc1"
            service = "dnp3"
            action = "allow"
            review_date = 2026-01-01
            expires = 2026-06-30
            """))
        codes = self.codes(report)
        for code in ("ZV-006", "ZV-007", "ZV-008", "ZV-009", "ZV-011"):
            self.assertIn(code, codes)

    def test_shadowed_rule(self):
        report = self.run_rules(GOOD_RULES + textwrap.dedent("""
            [[rule]]
            id = "R-5"
            source = "hmi1"
            destination = "plc1"
            service = "dnp3"
            action = "deny"
            """))
        shadowed = [f for f in report.findings if f.code == "ZV-010"]
        self.assertEqual([f.subject for f in shadowed], ["R-5"])

    def test_first_match_wins(self):
        # A deny placed before the allow blocks the required flow.
        rules = GOOD_RULES.replace('[[rule]]\nid = "R-1"', textwrap.dedent("""
            [[rule]]
            id = "R-0"
            source = "ESP"
            destination = "ESP"
            service = "any"
            action = "deny"

            [[rule]]
            id = "R-1\"""").strip(), 1)
        report = self.run_rules(rules)
        blocked = [f for f in report.findings if f.code == "ZV-003"]
        self.assertTrue(blocked and "R-0" in blocked[0].message)

    def test_bad_inputs_raise(self):
        with self.assertRaises(ModelError):
            load_flows(self._write("bad.toml", '[[flow]]\nid="x"\nsource="it1"\n'
                                   'destination="plc1"\nservice="dnp3"\ndisposition="maybe"\n'),
                       self.inv)
        with self.assertRaises(ModelError):
            load_inventory(self._write("empty.toml", '[meta]\nname="e"\n'))


class MonitorTests(MiniCase):
    def observe(self, rows):
        path = self._write("obs.csv", "timestamp,src_ip,dst_ip,protocol,dst_port\n" +
                           "\n".join(",".join(r) for r in rows) + "\n")
        return monitor(self.inv, self.flows, read_observations(str(path)))

    def test_baseline_traffic_is_quiet(self):
        result = self.observe([("t1", "10.3.0.2", "10.3.0.1", "tcp", "20000"),
                               ("t2", "10.2.0.1", "10.3.0.2", "tcp", "22")])
        self.assertEqual(result["anomalies"], [])
        self.assertEqual(result["within_baseline"], 2)

    def test_each_anomaly_type(self):
        result = self.observe([
            ("t1", "10.3.0.99", "10.3.0.1", "tcp", "20000"),   # ZM-001
            ("t2", "10.1.0.99", "10.1.0.1", "tcp", "22"),      # ZM-002
            ("t3", "10.3.0.1", "198.51.100.7", "tcp", "443"),  # ZM-003
            ("t4", "10.3.0.2", "10.3.0.1", "tcp", "4444"),     # ZM-004
            ("t5", "10.1.0.1", "10.3.0.2", "tcp", "22"),       # ZM-005
            ("t6", "10.3.0.1", "10.3.0.2", "tcp", "20000"),    # ZM-006
        ])
        codes = sorted(a["code"] for a in result["anomalies"])
        self.assertEqual(codes, ["ZM-001", "ZM-002", "ZM-003", "ZM-004", "ZM-005", "ZM-006"])

    def test_repeated_connections_are_aggregated(self):
        result = self.observe([("2026-01-01T00:00:02Z", "10.1.0.1", "10.3.0.2", "tcp", "22"),
                               ("2026-01-01T00:00:01Z", "10.1.0.1", "10.3.0.2", "tcp", "22")])
        self.assertEqual(len(result["anomalies"]), 1)
        a = result["anomalies"][0]
        self.assertEqual((a["count"], a["first_seen"]), (2, "2026-01-01T00:00:01Z"))


class ExampleTests(unittest.TestCase):
    """The worked example in docs/08 must stay reproducible."""

    def setUp(self):
        self.inv = load_inventory(EX / "inventory.toml")
        self.flows = load_flows(EX / "flows.toml", self.inv)

    def test_draft_rule_set_findings(self):
        default, rules = load_rules(EX / "rules-draft.toml")
        report = validate(self.inv, self.flows, default, rules, AS_OF)
        self.assertEqual((report.errors, report.warnings), (6, 7))
        self.assertEqual(sorted({f.code for f in report.findings}),
                         ["ZV-003", "ZV-004", "ZV-005", "ZV-006", "ZV-007",
                          "ZV-008", "ZV-009", "ZV-010", "ZV-011"])

    def test_remediated_rule_set_passes(self):
        default, rules = load_rules(EX / "rules-remediated.toml")
        report = validate(self.inv, self.flows, default, rules, AS_OF)
        self.assertEqual(report.findings, [])
        m = report.metrics
        self.assertEqual(m["required_permitted"], m["required_combinations"])
        self.assertEqual(m["prohibited_blocked"], m["prohibited_combinations"])
        self.assertEqual(m["excess_permitted_combinations"], 0)

    def test_observed_traffic(self):
        result = monitor(self.inv, self.flows, read_observations(str(EX / "observed-connections.csv")))
        self.assertEqual((result["high"], result["medium"]), (5, 1))

    def test_cli_exit_codes_and_json(self):
        args = ["--inventory", str(EX / "inventory.toml"), "--flows", str(EX / "flows.toml")]
        with open(os.devnull, "w") as null:
            stdout, sys.stdout = sys.stdout, null
            try:
                self.assertEqual(main(["validate", *args, "--rules", str(EX / "rules-draft.toml"),
                                       "--as-of", "2026-12-11"]), 1)
                self.assertEqual(main(["validate", *args, "--rules", str(EX / "rules-remediated.toml"),
                                       "--as-of", "2026-12-11"]), 0)
                self.assertEqual(main(["validate", *args, "--rules", "missing.toml"]), 2)
            finally:
                sys.stdout = stdout
        default, rules = load_rules(EX / "rules-remediated.toml")
        json.dumps(validate(self.inv, self.flows, default, rules, AS_OF).to_dict())


if __name__ == "__main__":
    unittest.main()
