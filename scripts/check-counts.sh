#!/usr/bin/env bash
# Gate: every total-skill-count and gate-count claim on a shipped surface must match
# reality. Prevents the stale-count drift (44 / 99 / 104 vs the real 112) the audit
# found across the manifests, the docs, and the site. Sub-counts are policed too:
# the README claimed "10 operating routines and 96 delivery skills" (106) against a
# library of 108, and "22 document templates" against 23, because the first version of
# this gate exempted sub-counts by design and the drift walked straight through the hole.
# Every number below is derived from disk. If a number cannot be derived, it does not
# get published.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"; cd "$ROOT"

python3 - <<'PY'
import glob, os, re, sys

N = len(glob.glob('skills/*/SKILL.md'))
GATES = 6
# The generator's own core list is the single source of truth for the split.
CORE = re.search(r"^core=\[(.*?)\]", open('scripts/sync-skills.sh').read(), re.M).group(1)
N_CORE = len(re.findall(r"'([a-z-]+)'", CORE))
N_LIB = N - N_CORE
N_TPL = len(glob.glob('templates/*.md'))
N_AGENTS = len(glob.glob('agents/*.md'))
# The surfaces are every file the Pages site publishes, read from the Pages workflow
# itself, plus the shipped files Pages does not serve. The list used to be typed out,
# eight files, and docs/roadmap.md, docs/eval.md and the scorecard went on saying 115
# for ten days after the catalog grew to 117, because nothing checked them.
def published():
    import subprocess
    out = []
    for line in open(".github/workflows/pages.yml"):
        m = re.search(r"\bcp\s+(\S+)\s+_pages/", line)
        if m:
            out += glob.glob(m.group(1))
    return out
# The deploy only runs when a file under its trigger paths changes. Until 2026-09-24 the
# triggers covered site/ and llms.txt while the deploy also published docs/, SKILLS.md and
# evals/, so a docs-only change merged and the live docs stayed stale: the roadmap said
# "read by 29 skills" on the site after the repo said 28. Every published file must match
# a trigger path, or the build fails.
def trigger_gaps():
    import fnmatch
    y = open(".github/workflows/pages.yml").read()
    m = re.search(r"^\s*paths:\s*\[(.*?)\]", y, re.M)
    pats = re.findall(r"'([^']+)'", m.group(1)) if m else []
    return [f for f in published() if not any(fnmatch.fnmatch(f, p) for p in pats)]
EXEMPT_PREFIX = ("evals/runs/",)     # dated records: they state what was true that day
SURFACES = sorted(set(published()) | {
    "README.md", "BRAND.md", "GLOSSARY.md", "CONTRIBUTING.md",
    ".claude-plugin/plugin.json", ".claude-plugin/marketplace.json",
}) 
SURFACES = [f for f in SURFACES if not f.startswith(EXEMPT_PREFIX)]
# On the headline surfaces every "N skills" is the total, so any N that is not the
# total is drift. In the docs, "N skills" is usually a subset ("across 14 skills"), so
# there a bare "N skills" only counts as a total claim when N is within a quarter of
# the real total: that catches a stale 99, 104, 112 or 115 and leaves "read by 29
# skills" alone. The exact phrasings below ("of 117 skills", "117 descriptions") are
# checked everywhere.
HEADLINE = {"README.md", "BRAND.md", "docs/getting-started.md", "docs/sales-page.md",
            "docs/pricing.md", "site/index.html", ".claude-plugin/plugin.json",
            ".claude-plugin/marketplace.json", "llms.txt", "SKILLS.md"}
HEAVY = re.search(r'^HEAVY="([^"]+)"', open("scripts/check-sections.sh").read(), re.M).group(1).split()
N_HEAVY = len(HEAVY)
skill_claim   = re.compile(r'\b(\d+)\s+(?:Claude\s+)?skills\b')   # \b: "python3 skills/" is not a claim
skill_hyphen  = re.compile(r'\b(\d+)-skill\b')
skill_receipt = re.compile(r'num">(\d+)</div><div class="ctx">skills')
gate_claim    = re.compile(r'(\d+)\s+gates\b')
gate_receipt  = re.compile(r'num">(\d+)</div><div class="ctx">gates')
# Phrasings that state the total without the words "N skills": the scorecard's
# "14 of 115", the roadmap's "skills of 115", getting-started's "the 115 command names",
# the eval doc's "115 descriptions". Each slipped past the first two patterns above.
denominator   = re.compile(r'\bof (?:the |all )?(\d{2,3})\s+(?:Claude\s+)?(?:skills|commands|command names|descriptions)\b')
skills_of     = re.compile(r'\bskills of (\d{2,3})\b')
total_nouns   = re.compile(r'\b(\d{3})\s+(?:skill\s+)?(?:descriptions|commands|command names)\b')
SUBCOUNTS = [
    (re.compile(r'(\d+)\s+core module skills\b'), lambda: N_CORE, 'core module skills'),
    (re.compile(r'(\d+)\s+workflow library\b'),   lambda: N_LIB,  'workflow library skills'),
    (re.compile(r'(\d+)\s+delivery skills\b'),    lambda: N_LIB,  'delivery skills'),
    (re.compile(r'(\d+)\s+document templates\b'), lambda: N_TPL,  'document templates'),
    (re.compile(r'(\d+)\s+agents\b'),             lambda: N_AGENTS, 'agents'),
    (re.compile(r'(\d+)\s+of them carrying the discipline sections'), lambda: N_HEAVY, 'heavy skills'),
]

fail = []
for f in SURFACES:
    if not os.path.exists(f):
        continue
    text = open(f).read()
    if f == "evals/baselines/scorecard.md":
        # only the generated summary is a claim; the rows and notes below it are history
        m = re.search(r"<!-- SUMMARY.*?<!-- /SUMMARY -->", text, re.S)
        text = m.group(0) if m else ""
    for i, raw in enumerate(text.splitlines(True), 1):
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
            k = int(m.group(1))
            if k != N and (f in HEADLINE or 0.75 * N <= k <= 1.25 * N):
                fail.append(f"{f}:{i} skill count {m.group(1)} != {N}: {raw.strip()[:80]}")
        for m in skill_hyphen.finditer(l):
            if int(m.group(1)) != N:
                fail.append(f"{f}:{i} skill count {m.group(1)} != {N}: {raw.strip()[:80]}")
        for m in gate_claim.finditer(l):
            if int(m.group(1)) != GATES:
                fail.append(f"{f}:{i} gate count {m.group(1)} != {GATES}: {raw.strip()[:80]}")
        for rx in (denominator, skills_of, total_nouns):
            for m in rx.finditer(l):
                if int(m.group(1)) != N:
                    fail.append(f"{f}:{i} skill total {m.group(1)} != {N}: {raw.strip()[:80]}")
        for rx, want, label in SUBCOUNTS:
            for m in rx.finditer(l):
                if int(m.group(1)) != want():
                    fail.append(f"{f}:{i} {label} {m.group(1)} != {want()}: {raw.strip()[:80]}")

for f in trigger_gaps():
    fail.append(f"{f} is published by the Pages deploy but no trigger path covers it, so edits to it never go live")

# The version names a set of skills. PR #59 added two skills and left the version at
# 2.0.0-alpha.7, so one version string named the 115 skills in the tag and the 117 on
# main. If the manifest's version already has a tag, the skills on disk must be exactly
# the skills in that tag; otherwise the version has to move. With no tags visible this
# fails rather than passing unchecked: a check that cannot see what it compares against
# is not a check. CI fetches tags for this reason.
import json, subprocess
version = json.load(open(".claude-plugin/plugin.json"))["version"]
tags = subprocess.run(["git", "tag", "--list"], capture_output=True, text=True).stdout.split()
if not tags:
    fail.append("no git tags visible, so the version cannot be checked against its tag; fetch tags (CI: fetch-depth 0)")
elif f"v{version}" in tags:
    at_tag = subprocess.run(["git", "ls-tree", "-d", "--name-only", f"v{version}", "skills/"],
                            capture_output=True, text=True).stdout.split()
    at_tag = {x.split("/", 1)[1] for x in at_tag if not x.endswith("/_lib")}
    on_disk = {p.split("/")[1] for p in glob.glob("skills/*/SKILL.md")}
    if at_tag != on_disk:
        added, removed = sorted(on_disk - at_tag), sorted(at_tag - on_disk)
        fail.append(f"version {version} is already tagged with {len(at_tag)} skills, disk has {len(on_disk)} "
                    f"(added {added or 'none'}, removed {removed or 'none'}); bump the version in both manifests")

if fail:
    print("check-counts: FAIL")
    for x in fail:
        print("  " + x)
    sys.exit(1)
print(f"check-counts: OK ({N} skills = {N_CORE} core + {N_LIB} library, {N_HEAVY} heavy, "
      f"{GATES} gates, {N_TPL} templates, {N_AGENTS} agents, across {len(SURFACES)} surfaces; "
      f"version {version} {'matches its tag' if f'v{version}' in tags else 'is not yet tagged'})")
PY
