#!/usr/bin/env bash
# One command, full confidence: the six gates, the agent files, and the bundled engine.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"; cd "$ROOT"

echo "== gates =="
"$ROOT/scripts/sync-skills.sh"

echo "== no-drift: generated catalogs match the committed copies =="
git diff --exit-code -- SKILLS.md docs/commands.md llms.txt site/facts.json \
  || { echo "  FAIL: SKILLS.md, docs/commands.md, llms.txt, or site/facts.json is stale. Run scripts/sync-skills.sh and commit the result."; exit 1; }

echo "== counts: every published count matches disk, and the version matches its tag =="
"$ROOT/scripts/check-counts.sh"

echo "== paths: agency vault paths follow the client canon =="
"$ROOT/scripts/check-paths.sh"

echo "== refs: every /command in a skill body resolves =="
"$ROOT/scripts/check-refs.sh"

echo "== templates: every template is named by setup or a skill =="
"$ROOT/scripts/check-templates.sh"

echo "== routing: collision pairs disambiguated both ways; one severity vocabulary =="
python3 "$ROOT/scripts/check-routing.py"

echo "== contract: every artifact Outputs promise is addressed by a Process step =="
python3 "$ROOT/scripts/check-contract.py"

echo "== routing accuracy: skills win the trigger phrases they declare =="
python3 "$ROOT/scripts/check-routing-accuracy.py"

echo "== constraints: channel and claim skills read the constraints file first =="
python3 "$ROOT/scripts/check-constraints.py"

echo "== firewall self-test: a planted cross-client leak is caught =="
"$ROOT/scripts/test-firewall.sh"

echo "== agents validate =="
python3 - <<'PY'
import glob, sys
bad = 0
files = sorted(glob.glob('agents/*.md'))
for f in files:
    parts = open(f).read().split('---', 2)
    if len(parts) < 3:
        bad += 1; print("  agent missing frontmatter:", f); continue
    fm = parts[1]
    for k in ('name:', 'description:', 'tools:'):
        if k not in fm:
            bad += 1; print(f"  {f} missing {k}")
print(f"  {len(files)} agents checked, {bad} problems")
sys.exit(1 if bad else 0)
PY

echo "== calendar connector: folding, escaping, cancellations, recurrence =="
python3 "$ROOT/scripts/test-ics.py"

echo "== ledger engine: position, pace and freshness stay three separate answers =="
python3 "$ROOT/scripts/test-ledger.py"

echo "== final-step scanner: catches what runs miss, quiet on honest text =="
python3 "$ROOT/scripts/test-scan.py"

echo "== stop hook: scans the reply that is actually sent =="
python3 "$ROOT/scripts/test-reply-scan.py"

echo "== secret-file hook: writes are blocked the same way reads are =="
python3 "$ROOT/scripts/test-security-hook.py"

echo "== bundled-engine smoke test =="
python3 skills/business-review/scripts/rollup.py examples/solo-vault/Memory/kpi-ledger.md \
  | python3 -c "import sys,json; d=json.load(sys.stdin); assert d['metrics'], 'no metrics'; print(f\"  engine ok: {len(d['metrics'])} metrics from {d['rows']} rows\")"

echo "== scorecard summary: the dashboard matches the rows it summarizes =="
python3 "$ROOT/scripts/scorecard-summary.py" --check

echo "== eval corpus =="
python3 "$ROOT/scripts/eval.py" validate

echo "== verify passed =="
