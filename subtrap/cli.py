import argparse
import json
import sys
from datetime import date

from . import __version__
from .detect import detect
from .io import load_csv


def main(argv=None):
    p = argparse.ArgumentParser(prog="subtrap", description="Find the subscriptions hiding in your bank statement. Nothing leaves your computer.")
    p.add_argument("csv", nargs="+", help="one or more CSV exports from your bank or card")
    p.add_argument("--json", action="store_true", help="machine-readable output")
    p.add_argument("--dayfirst", action="store_true", help="dates look like 31/01/2026")
    p.add_argument("--charges-positive", action="store_true", help="your bank writes charges as positive numbers")
    p.add_argument("--version", action="version", version=f"subtrap {__version__}")
    a = p.parse_args(argv)
    txns = []
    for path in a.csv:
        txns += load_csv(path, charges_negative=False if a.charges_positive else None, dayfirst=a.dayfirst)
    today = max((t.day for t in txns), default=date.today())
    subs = detect(txns, today=today)
    if a.json:
        json.dump([{**s.__dict__, "first": str(s.first), "last": str(s.last)} for s in subs], sys.stdout, indent=2)
        print()
        return
    active = [s for s in subs if "looks stopped" not in s.flags]
    if not subs:
        print("No recurring charges found. Either you're very disciplined or the CSV needs more months (3+ works best).")
        return
    print(f"\n  subtrap found {len(active)} active subscription(s)\n")
    for s in subs:
        tag = "  " + ", ".join(s.flags) if s.flags else ""
        print(f"  {s.name:<22} {s.amount:>8.2f} {s.cadence:<9} = {s.yearly_cost:>8.2f}/yr{tag}")
        if s.cancel_url and "looks stopped" not in s.flags:
            print(f"  {'':<22} cancel: {s.cancel_url}")
    total = sum(s.yearly_cost for s in active)
    print(f"\n  Total: {total:,.2f} a year ({total / 12:,.2f} a month)\n")
