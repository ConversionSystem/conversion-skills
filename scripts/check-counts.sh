#!/usr/bin/env bash
# Gate: every total-skill-count and gate-count claim on a shipped surface must match
# reality. Prevents the stale-count drift (44 / 99 / 104 vs the real 112) the audit
# found across the manifests, the docs, and the site. Sub-counts like "96 delivery
# skills" or "9 workflows" are not total claims and are intentionally not policed here.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"; cd "$ROOT"

python3 - <<'PY'
import glob, os, re, sys

N = len(glob.glob('skills/*/SKILL.md'))
GATES = 6
SURFACES = [
    'README.md', 'BRAND.md',
    'docs/getting-started.md', 'docs/sales-page.md', 'docs/pricing.md',
    'site/index.html', '.claude-plugin/plugin.json', '.claude-plugin/marketplace.json',
]
skill_claim   = re.compile(r'(\d+)\s+(?:Claude\s+)?skills\b')
skill_hyphen  = re.compile(r'(\d+)-skill\b')
skill_receipt = re.compile(r'num">(\d+)</div><div class="ctx">skills')
gate_claim    = re.compile(r'(\d+)\s+gates\b')
gate_receipt  = re.compile(r'num">(\d+)</div><div class="ctx">gates')

fail = []
for f in SURFACES:
    if not os.path.exists(f):
        continue
    for i, raw in enumerate(open(f), 1):
        l = raw.replace('`', ' ')          # so "`5` gates" and "`44` skills" are seen
        for m in skill_receipt.finditer(l):
            if int(m.group(1)) != N:
                fail.append(f"{f}:{i} skills receipt {m.group(1)} != {N}")
        for m in gate_receipt.finditer(l):
            if int(m.group(1)) != GATES:
                fail.append(f"{f}:{i} gates receipt {m.group(1)} != {GATES}")
        # strip the receipt spans so their bare numbers are not double-counted as prose
        l = re.sub(r'num">\d+</div>', '', l)
        for m in skill_claim.finditer(l):
            if int(m.group(1)) != N:
                fail.append(f"{f}:{i} skill count {m.group(1)} != {N}: {raw.strip()[:80]}")
        for m in skill_hyphen.finditer(l):
            if int(m.group(1)) != N:
                fail.append(f"{f}:{i} skill count {m.group(1)} != {N}: {raw.strip()[:80]}")
        for m in gate_claim.finditer(l):
            if int(m.group(1)) != GATES:
                fail.append(f"{f}:{i} gate count {m.group(1)} != {GATES}: {raw.strip()[:80]}")

if fail:
    print("check-counts: FAIL")
    for x in fail:
        print("  " + x)
    sys.exit(1)
print(f"check-counts: OK ({N} skills, {GATES} gates stated consistently)")
PY
