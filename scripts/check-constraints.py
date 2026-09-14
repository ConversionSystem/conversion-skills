#!/usr/bin/env python3
"""Constraints guardrail: a skill that plans a channel or writes a public claim must read
the client's constraints file first.

The failure this prevents is concrete. A licensed operator in a regulated category installs
the OS, asks how to get more customers, and a channel skill hands back a confident plan for
a platform that will never accept the business. The plan is competent and unusable, and for
some operators a non-compliant placement carries licence exposure, not just a rejected ad.

Three assertions:

  1. COVERAGE. Every skill in the channel and claim sets carries a CONSTRAINTS FIRST line in
     its Guardrails.
  2. NO GAPS BY DEFAULT. Every skills/ads-* directory is in the channel set, so the next ad
     platform added cannot ship without the guardrail just because someone forgot this list.
  3. THE FILE IS REAL. The template ships, and both scaffolders (/setup for Company/, /client
     for the per-client copy) actually create it. A guardrail pointing at a file nothing
     creates is worse than no guardrail.
"""
import glob, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

CHANNEL = """ads-audit ads-budget ads-competitor ads-creative ads-google ads-landing
ads-linkedin ads-meta ads-microsoft ads-plan ads-tiktok ads-youtube""".split()

CLAIM = """blog-post landing-page social-post linkedin-writer newsletter email-sequence
email-personalize repurpose copy-optimize case-study testimonial wp-publish wp-refresh
seo-content press-release newswire-submit""".split()

MARKER = "CONSTRAINTS FIRST"


def guardrails(slug):
    t = open(f"skills/{slug}/SKILL.md").read()
    m = re.search(r"## Guardrails\n(.*?)(\n## |\Z)", t, re.S)
    return m.group(1) if m else ""


def main():
    bad = 0

    # 1. coverage
    for slug in CHANNEL + CLAIM:
        p = f"skills/{slug}/SKILL.md"
        if not os.path.isfile(p):
            print(f"  listed skill does not exist: {slug}"); bad = 1; continue
        if MARKER not in guardrails(slug):
            print(f"  {slug} plans a channel or writes public claims but has no {MARKER} guardrail")
            bad = 1

    # 2. no gaps by default: every ads-* skill must be covered
    for d in sorted(glob.glob("skills/ads-*")):
        slug = os.path.basename(d)
        if slug not in CHANNEL:
            print(f"  {slug} is an ads skill but is not in the channel set of this gate")
            bad = 1

    # 3. the file the guardrail names is actually created
    if not os.path.isfile("templates/constraints.md"):
        print(f"  templates/constraints.md does not ship, but {len(CHANNEL) + len(CLAIM)} skills tell users to read it")
        bad = 1
    for slug, needle, what in (
        ("setup", "Company/constraints.md", "the Company constraints file"),
        ("client", "constraints", "the per-client constraints file"),
    ):
        if needle not in open(f"skills/{slug}/SKILL.md").read():
            print(f"  /{slug} does not scaffold {what}")
            bad = 1

    if bad:
        print("check-constraints: FAIL")
        return 1
    print(f"check-constraints: OK ({len(CHANNEL)} channel + {len(CLAIM)} claim skills guarded, "
          f"template ships, both scaffolders create it)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
