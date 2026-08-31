#!/usr/bin/env python3
"""business-review engine. Deterministic scorecard from the KPI ledger.

Optional. The skill runs this when Python 3 is available, else it follows the
prose Process by hand. Shared parsing lives in skills/_lib/ledger.py.
Reads only; writes nothing; no credentials.

Usage:
  python3 rollup.py <path-to/Memory/kpi-ledger.md> [baseline.json] [options]

Options:
  --window START:END   the dated goal window, e.g. --window 2026-05-01:2026-09-30.
                       Normally the period Company/strategy.md commits to. Without
                       it every vs_pace is null, because pace without a deadline is
                       a guess, not a fact.
  --as-of DATE         the date to measure freshness and elapsed time against.
                       Defaults to the latest date in the ledger, so the same
                       ledger always yields the same scorecard.
  --stale-days N       days since a metric's latest row before it reports stale
                       (default 30).
"""
import sys
import os
import json

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "_lib"))
import ledger  # noqa: E402


def main():
    argv = sys.argv[1:]
    window, as_of, stale_days, positional = None, None, ledger.STALE_DAYS, []
    i = 0
    while i < len(argv):
        a = argv[i]
        if a == "--window" and i + 1 < len(argv):
            raw = argv[i + 1]
            if ":" not in raw:
                print(json.dumps({"error": "bad --window, expected START:END", "got": raw}))
                return 2
            start, _, end = raw.partition(":")
            window = {"start": start, "end": end}
            i += 2
        elif a == "--as-of" and i + 1 < len(argv):
            as_of = argv[i + 1]
            i += 2
        elif a == "--stale-days" and i + 1 < len(argv):
            try:
                stale_days = int(argv[i + 1])
            except ValueError:
                print(json.dumps({"error": "bad --stale-days, expected an integer", "got": argv[i + 1]}))
                return 2
            i += 2
        elif a.startswith("--"):
            print(json.dumps({"error": "unknown option", "got": a}))
            return 2
        else:
            positional.append(a)
            i += 1

    ledger_path = positional[0] if positional else "Memory/kpi-ledger.md"
    if not os.path.exists(ledger_path):
        print(json.dumps({"error": "ledger not found", "path": ledger_path}))
        return 1

    baseline = None
    if len(positional) > 1 and os.path.exists(positional[1]):
        baseline = json.load(open(positional[1], encoding="utf-8"))

    rows = ledger.parse_ledger(ledger_path)
    cards = ledger.scorecard(rows, baseline, window=window, as_of=as_of, stale_days=stale_days)
    out = {"rows": len(rows), "window": window, "stale_days": stale_days, "metrics": cards}
    if cards:
        out["as_of"] = as_of or max((c["date"] for c in cards), default=None)
    print(json.dumps(out, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
