#!/usr/bin/env python3
"""Constraints guardrail: a skill that plans a channel or writes a public claim must read
the client's constraints file first.

The failure this prevents is concrete. A licensed operator in a regulated category installs
the OS, asks how to get more customers, and a channel skill hands back a confident plan for
a platform that will never accept the business. The plan is competent and unusable, and for
some operators a non-compliant placement carries licence exposure, not just a rejected ad.

Four assertions:

  1. COVERAGE. Every skill in the channel and claim sets carries a CONSTRAINTS FIRST line in
     its Guardrails.
  1b. PERFORMED, NOT DECLARED. The same skills read the constraints file in Process step 1
     or 2, before anything is planned or drafted. Until 2026-09-24 this gate checked only the
     Guardrails line, and 26 of the 28 skills it passed never mentioned the file in their
     Process at all. A rule that lives only in Guardrails is background the model reads, not
     a step it executes: judged runs showed it twice, for the signals rule and for the brand
     scan. This is the highest-stakes case of the three, because for a regulated business a
     channel planned around the file is a licence risk, not a style miss.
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


def early_steps(slug, n=2):
    """The text of Process steps 1..n, where a read has to happen to come before planning."""
    t = open(f"skills/{slug}/SKILL.md").read()
    m = re.search(r"^## Process\n(.*?)^## Outputs", t, re.S | re.M)
    if not m:
        return ""
    steps = re.findall(r"^(\d+)\.(.*)$", m.group(1), re.M)
    return " ".join(body for num, body in steps if int(num) <= n)


def main():
    bad = 0

    # 1. coverage, and 1b. performed in the steps, not only declared in Guardrails
    for slug in CHANNEL + CLAIM:
        p = f"skills/{slug}/SKILL.md"
        if not os.path.isfile(p):
            print(f"  listed skill does not exist: {slug}"); bad = 1; continue
        if MARKER not in guardrails(slug):
            print(f"  {slug} plans a channel or writes public claims but has no {MARKER} guardrail")
            bad = 1
        if not re.search(r"constraints\.md|constraints file", early_steps(slug)):
            print(f"  {slug} declares {MARKER} but no Process step 1 or 2 reads the constraints file")
            bad = 1
        # 2026-09-25: three runs across two batches (press-release, newswire-submit, linkedin-writer)
        # missed Acme's two named approvers: constraints.md names Dana, people.md names Sam.
        elif not re.search(r"different approver", early_steps(slug)):
            print(f"  {slug} reads the constraints file but its step 1 or 2 never says what to do when another file names a different approver")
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
    print(f"check-constraints: OK ({len(CHANNEL)} channel + {len(CLAIM)} claim skills read the file in step 1 or 2 and surface a second approver, "
          f"template ships, both scaffolders create it)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
