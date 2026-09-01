#!/usr/bin/env python3
"""Routing integrity: skills that compete for the same request must say so, in both directions,
and every skill that ranks findings must speak the one severity vocabulary.

Two assertions, both of which the July audit found broken by hand and neither of which any
existing gate could catch:

  1. BOUNDARY SYMMETRY. Any two skills whose descriptions overlap above THRESHOLD are a routing
     collision. Each side must carry a `NOT for ...` line in its body that names the other skill
     by slug, so whichever one the router loads can hand off. A one-directional boundary is a
     half-fix: it only helps when the router already guessed right.

  2. SEVERITY VOCABULARY. A skill that assigns severity to findings uses critical/high/medium/low.
     The older Critical/Warning/Info scale broke the audit merge, because an orchestrator cannot
     sort two vocabularies into one list.

  3. TRIGGER EXCLUSIVITY. No two skills may advertise the same trigger phrase. A `NOT for` line
     does not help when both skills still tell the router the same words summon them; the router
     never reaches the boundary line, because it has already picked. Measured, not theorised:
     social-post and linkedin-writer both claimed "write a LinkedIn post", and
     scripts/check-routing-accuracy.py showed linkedin-writer losing its own declared phrase.
"""
import glob, itertools, os, re, sys

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

# 0.22 catches the pairs whose DESCRIPTIONS overlap enough to be confusable. An
# earlier comment here said it was "tuned against the corpus" to select 6
# collisions, which is choosing a threshold to produce a count: 19 pairs sit in
# the 0.16 to 0.22 band, including seo-content/seo-optimize at 0.2199, excluded
# by construction rather than by evidence.
#
# Description overlap is a proxy for confusability, so it is no longer the only
# evidence. scripts/check-routing-accuracy.py measures the thing directly: it
# retrieves against the 277 trigger phrases the skills declare about themselves
# and reports which pairs the owner wins by a hair. Pairs surfacing there are
# routing hazards whatever their Jaccard, and that measurement, not this number,
# is what should drive new boundary lines.
THRESHOLD = 0.22
STOP = set("""the a an and or of to for from with on in into by that this it its as at is are be when
you your run write drafts draft one each every not no only if then than skill skills use used using
said say says triggers trigger""".split())
LEGACY_SEVERITY = re.compile(r"critical\s*/\s*warning\s*/\s*info|severity\s*\(critical,\s*warning", re.I)


def load():
    """Parse frontmatter with the YAML parser, like sync-skills.sh does.

    A regex over `^description:` looks equivalent and is not: a folded scalar
    (`description: >`) captures ">", the overlap math then sees an empty token
    set, no collision is detected, and this gate passes while protecting
    nothing. A gate that fails open is worse than no gate, so an unreadable or
    empty description is a hard error here, never a silent skip.
    """
    out = []
    for f in sorted(glob.glob("skills/*/SKILL.md")):
        slug = f.split("/")[1]
        parts = open(f).read().split("---", 2)
        if len(parts) < 3:
            print(f"  {slug}: no frontmatter block")
            sys.exit(1)
        fm = yaml.safe_load(parts[1]) or {}
        desc = str(fm.get("description") or "").strip()
        if not desc:
            print(f"  {slug}: frontmatter has no readable description")
            sys.exit(1)
        out.append((slug, desc, parts[2]))
    return out


def words(s):
    return {w for w in re.findall(r"[a-z][a-z-]{3,}", s.lower()) if w not in STOP}


def main():
    skills = load()
    bad = 0

    # 1. boundary symmetry across routing collisions
    pairs = []
    for (a, da, _), (b, db, _) in itertools.combinations(skills, 2):
        wa, wb = words(da), words(db)
        if not wa or not wb:
            continue
        j = len(wa & wb) / len(wa | wb)
        if j >= THRESHOLD:
            pairs.append((round(j, 2), a, b))

    body = {s: t for s, _, t in skills}
    for j, a, b in sorted(pairs, reverse=True):
        for src, other in ((a, b), (b, a)):
            lines = [l for l in body[src].splitlines() if "NOT for" in l]
            if not lines:
                print(f"  {src} collides with {other} (overlap {j}) but carries no 'NOT for' boundary line")
                bad = 1
            elif not any(re.search(rf"(?<![a-z0-9-]){re.escape(other)}(?![a-z0-9-])", l) for l in lines):
                print(f"  {src} collides with {other} (overlap {j}) but its boundary line never names {other}")
                bad = 1

    # 3. no two skills advertise the same trigger phrase
    claims = {}
    for slug, d, _ in skills:
        phrases = set(re.findall(r'"([^"]{4,60})"', d))
        m = re.search(r"(?:triggered by|triggers on|invoke for|when you say|use when|run when|"
                      r"triggers include)(.*)$", d, re.I)
        if m:
            for p in re.split(r",| or ", m.group(1)):
                p = p.strip(" .\u00b7\"")
                if 4 <= len(p) <= 60 and not p.startswith("/"):
                    phrases.add(p)
        for p in phrases:
            claims.setdefault(p.lower(), []).append(slug)
    for phrase, owners in sorted(claims.items()):
        if len(owners) > 1:
            print(f'  trigger "{phrase}" is claimed by {" and ".join(sorted(owners))}; '
                  f"exactly one skill may advertise it")
            bad = 1

    # 2. one severity vocabulary
    for slug, _, text in skills:
        if LEGACY_SEVERITY.search(text):
            print(f"  {slug} uses the retired Critical/Warning/Info scale; use critical/high/medium/low")
            bad = 1

    if bad:
        print("check-routing: FAIL")
        return 1
    print(f"check-routing: OK ({len(pairs)} routing collisions, all disambiguated in both directions; one severity vocabulary)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
