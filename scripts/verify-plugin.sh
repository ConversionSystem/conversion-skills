#!/usr/bin/env bash
# Plugin package gate.
# Runs the secret scan, the firewall self-test, and every scripts/verify.sh
# step that still applies after packaging exclusions. Does not edit or delete
# the library gates. The scorecard and eval steps read evals/, which this
# package does not ship; they are reported here and left in scripts/.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

echo "== secrets =="
"$ROOT/scripts/scan-secrets.sh"

echo "== firewall self-test =="
"$ROOT/scripts/test-firewall.sh"

echo "== frontmatter =="
python3 "$ROOT/scripts/check-frontmatter.py"

echo "== manifests =="
python3 "$ROOT/scripts/check-manifests.py"

echo "== plugin paths =="
python3 "$ROOT/scripts/check-plugin-paths.py"

echo "== sync-skills (validation, catalogs, six gates) =="
"$ROOT/scripts/sync-skills.sh"

echo "== no-drift: generated catalogs match the committed copies =="
git diff --exit-code -- SKILLS.md docs/commands.md llms.txt site/facts.json \
  || { echo "  FAIL: SKILLS.md, docs/commands.md, llms.txt, or site/facts.json is stale. Run scripts/sync-skills.sh and commit the result."; exit 1; }

echo "== counts =="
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

echo "== calendar connector =="
python3 "$ROOT/scripts/test-ics.py"

echo "== ledger engine =="
python3 "$ROOT/scripts/test-ledger.py"

echo "== final-step scanner =="
python3 "$ROOT/scripts/test-scan.py"

echo "== bundled-engine smoke test =="
python3 skills/business-review/scripts/rollup.py examples/solo-vault/Memory/kpi-ledger.md \
  | python3 -c "import sys,json; d=json.load(sys.stdin); assert d['metrics'], 'no metrics'; print(f\"  engine ok: {len(d['metrics'])} metrics from {d['rows']} rows\")"

echo "== scorecard summary =="
if [ -f evals/baselines/scorecard.md ]; then
  python3 "$ROOT/scripts/scorecard-summary.py" --check
else
  echo "  EXPLAINED: scripts/scorecard-summary.py --check reads evals/baselines/scorecard.md."
  echo "  evals/ is excluded from this package. The script is still in scripts/ and was not edited."
fi

echo "== eval corpus =="
if [ -d evals/fixtures ]; then
  python3 "$ROOT/scripts/eval.py" validate
else
  echo "  EXPLAINED: scripts/eval.py validate reads evals/fixtures and evals/baselines/scorecard.md."
  echo "  evals/ is excluded from this package. The script is still in scripts/ and was not edited."
fi

echo "== verify-plugin passed =="
