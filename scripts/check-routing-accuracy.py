#!/usr/bin/env python3
"""Routing accuracy: can a retriever pick the right skill from its own trigger phrase?

Every skill ships a description, about 8,000 tokens in all, and a router reads them to
choose one. Nothing measured whether that choice is possible. This does.

THE CORPUS IS NOT INVENTED FOR THE TEST. Skills declare quoted trigger phrases
inside their own descriptions ("audit my ads", "rebalance campaigns"). Those
phrases are the cases. Each one is scored against every description with a
tf-idf retriever, and the owning skill should rank first. The run prints the
current counts; they are not restated here, because restated counts drift.

THIS IS A PROXY AND THE NUMBER IS AN UPPER BOUND. It measures a bag-of-words
retriever, not Claude. It is also generous by construction: every phrase is
lifted from its owner's description, so the owner has home-field advantage no
real user query gives it. A MISS here is therefore strong evidence of a genuine
routing hazard, while a HIT proves much less. Read failures, not the score.

MARGIN is the useful signal. A phrase the owner wins by a hair is a phrase a
real router can lose. Pairs that repeatedly come within MIN_MARGIN are exactly
the pairs that need `NOT for ...` boundary lines, which is what
scripts/check-routing.py enforces.
"""
import glob
import math
import re
import sys
from collections import Counter, defaultdict

import yaml

MIN_TOP1 = 0.90      # regression floor, not a target
MIN_MARGIN = 0.05    # below this the owner won by a hair


def toks(s):
    return re.findall(r"[a-z][a-z-]{2,}", s.lower())


desc = {}
for f in sorted(glob.glob("skills/*/SKILL.md")):
    slug = f.split("/")[1]
    fm = yaml.safe_load(open(f).read().split("---", 2)[1]) or {}
    desc[slug] = str(fm.get("description") or "")

slugs = sorted(desc)
dtoks = {s: Counter(toks(desc[s])) for s in slugs}
df = Counter()
for s in slugs:
    df.update(set(dtoks[s]))
N = len(slugs)
idf = {w: math.log(N / (1 + c)) for w, c in df.items()}


def score(query, slug):
    """tf-idf with length normalization.

    An earlier version scored on set membership alone. That made ads-google and
    ads-microsoft score identically on "google ads" (both descriptions contain
    both words), and the tie fell to whichever slug sorted first, which the test
    then reported as a routing miss. It was an artifact of the tie-break, not a
    defect in the skill. Term frequency and length normalization break those ties
    on evidence; genuine ties are reported as ties, never as misses.
    """
    d = dtoks[slug]
    n = sum(d.values()) or 1
    return sum((1 + math.log(d[w])) * idf.get(w, 0.0)
               for w in set(toks(query)) if w in d) / math.sqrt(n)


cases = [(s, p) for s in slugs for p in re.findall(r'"([^"]{4,60})"', desc[s])]
misses, thin, ties = [], [], []
near = Counter()
for owner, phrase in cases:
    ranked = sorted(((score(phrase, s), s) for s in slugs), reverse=True)
    top, second = ranked[0], ranked[1]
    if top[1] != owner:
        if abs(top[0] - dict((b, a) for a, b in ranked)[owner]) < 1e-9:
            ties.append((phrase, owner, top[1]))   # a tie is not a miss
            continue
        misses.append((phrase, owner, top[1]))
        continue
    margin = (top[0] - second[0]) / top[0] if top[0] else 0.0
    if margin < MIN_MARGIN:
        thin.append((phrase, owner, second[1], round(margin, 3)))
        near[tuple(sorted((owner, second[1])))] += 1

top1 = 1 - len(misses) / len(cases)
print(f"routing accuracy: {len(cases)} declared trigger phrases from {len({o for o,_ in cases})} skills")
print(f"  top-1 (owner ranked first): {top1:.1%}  [{len(cases)-len(misses)}/{len(cases)}]")
print(f"  won by less than {MIN_MARGIN:.0%}:      {len(thin)}")
print(f"  exact ties (not counted as misses):  {len(ties)}")

if misses:
    print("\n  MISSES: a phrase the skill declares about itself lands on another skill")
    for phrase, owner, got in misses:
        print(f'    "{phrase}" declared by {owner}, retrieved {got}')
if near:
    print(f"\n  confusable pairs (won by a hair, most frequent first):")
    for (a, b), c in near.most_common(10):
        print(f"    {c}x  {a} / {b}")

if top1 < MIN_TOP1:
    print(f"\nFAIL: top-1 {top1:.1%} below the {MIN_TOP1:.0%} floor")
    sys.exit(1)
print(f"\ncheck-routing-accuracy: OK (top-1 {top1:.1%}, floor {MIN_TOP1:.0%})")
