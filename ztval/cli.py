"""Command-line interface.

    python -m ztval validate --inventory INV --flows FLOWS --rules RULES [--as-of YYYY-MM-DD] [--json]
    python -m ztval monitor  --inventory INV --flows FLOWS --observed CSV [--json]

Exit status: 0 = pass, 1 = findings at ERROR (validate) or HIGH (monitor), 2 = input error.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import sys

from . import __version__
from .model import ModelError, load_flows, load_inventory, load_rules
from . import monitor as mon
from . import validate as val


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(prog="ztval", description=__doc__.splitlines()[0])
    parser.add_argument("--version", action="version", version=f"ztval {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)

    p_val = sub.add_parser("validate", help="check a rule set against the documented flow list")
    p_val.add_argument("--inventory", required=True)
    p_val.add_argument("--flows", required=True)
    p_val.add_argument("--rules", required=True)
    p_val.add_argument("--as-of", help="evaluation date for review/expiry checks (default: today)")
    p_val.add_argument("--json", action="store_true", help="print machine-readable JSON")

    p_mon = sub.add_parser("monitor", help="compare observed connections with the flow baseline")
    p_mon.add_argument("--inventory", required=True)
    p_mon.add_argument("--flows", required=True)
    p_mon.add_argument("--observed", required=True)
    p_mon.add_argument("--json", action="store_true", help="print machine-readable JSON")

    args = parser.parse_args(argv)
    try:
        inv = load_inventory(args.inventory)
        flows = load_flows(args.flows, inv)
        if args.command == "validate":
            as_of = dt.date.fromisoformat(args.as_of) if args.as_of else None
            default_action, rules = load_rules(args.rules)
            report = val.validate(inv, flows, default_action, rules, as_of)
            print(json.dumps(report.to_dict(), indent=2) if args.json else val.render_text(report))
            return 1 if report.errors else 0
        result = mon.monitor(inv, flows, mon.read_observations(args.observed))
        print(json.dumps(result, indent=2) if args.json else mon.render_text(result))
        return 1 if result["high"] else 0
    except (ModelError, ValueError) as exc:
        print(f"ztval: error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
