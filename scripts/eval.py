#!/usr/bin/env python3
"""Conversion Skills output-quality eval harness.

Commands:
  validate              check the fixture corpus is well formed and points at real skills (CI safe, deterministic).
  checklist <skill>     print the scoring sheet for a skill: the deterministic auto-checks plus the judge dimensions.
  score <skill> <file>  run the deterministic auto-checks on a recorded skill output, append a row to the scorecard.

The auto-checks catch structural quality drift for free. The judge dimensions are subjective and
are scored by a person or by the judge agent (agents/judge.md). See docs/eval.md for the method.
"""
import json, glob, os, re, sys
from datetime import date

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
FIX_DIR = "evals/fixtures"
SCORECARD = "evals/baselines/scorecard.md"

# The blocklist is read from BRAND.md at import, never restated. The earlier hand-typed
# copy had not drifted yet, but the colour check's copy had, and the daily run that
# wrote "north-star" after scanning the vault's own brand file showed the two lists
# were already being read from different places.
def _banned_from_brand(path="BRAND.md"):
    try:
        text = open(path).read()
    except FileNotFoundError:
        return []
    m = re.search(r"^## The blocklist\n(?:.*\n)*?^([^#\n][^\n]*\u00b7[^\n]*)$", text, re.M)
    if not m:
        return []
    words = [w.strip() for w in m.group(1).split("\u00b7") if w.strip()]
    out = []
    for w in words:
        out.append(w)
        if " " in w:
            out.append(w.replace(" ", "-"))
    return out
BANNED = _banned_from_brand()

PLACEHOLDERS = ["tbd", "todo", "[check]", "lorem ipsum", "xxxx", "[your ", "[insert", "[company name]",
                "[name]", "[placeholder", "{placeholder", "placeholder text", "fixme"]
# An unfilled slot is a bracketed lowercase phrase that is not a markdown link or a
# checkbox: "[add Beehiiv link]", "[newsletter signup link]". The fixed list above only
# knew a few wordings and let those through, while flagging the bare word "placeholder"
# in an honest sentence ("use a bold sans-serif as a placeholder until the owner sets
# one"). Both found in the 2026-09-25 YouTube batch.
# no commas inside: a YAML tag list like [content, youtube, brief] is data, not a slot
BRACKET_SLOT = re.compile(r"\[(?!x\]|\s\])[a-z][A-Za-z0-9 .'/-]{1,40}\](?!\()")

# Angle-bracket stubs (<figure>, <note>, <your name>) are the same defect as [insert] and were
# missed until a judged run shipped an unfilled <figure>. Tag names are useless for telling a stub
# from markup (<figure> is both), so the document decides: an HTML document is exempt, and in any
# other document a bare <word> is a stub.
ANGLE_STUB = re.compile(r"<([a-z][a-z ._-]{1,28})>")
IS_HTML = re.compile(r"<!doctype html|<html[ >]", re.I)
# A scored file named .html is HTML whether or not it carries a doctype; a dashboard
# that opened with a provenance comment and <title> had every tag reported as a stub.
def _is_html(text, path=""):
    return bool(IS_HTML.search(text)) or path.lower().endswith((".html", ".htm"))

# Brand colours are derived from the token file at score time, never restated.
# A fixture hardcoded nine hex values while assets/brand-tokens.css defined eleven,
# so an on-token grey (#5e5e5e, --cs-mute) was reported as invented and the five
# colours that actually were invented sat behind it, unreported.
TOKEN_FILE = "assets/brand-tokens.css"
def _off_token_colours(text):
    try:
        tokens = {h.lower() for h in re.findall(r"#[0-9a-fA-F]{6}\b", open(TOKEN_FILE).read())}
    except FileNotFoundError:
        return ["token file missing: " + TOKEN_FILE]
    def expand(h):
        h = h.lower()
        return h if len(h) == 7 else "#" + "".join(c * 2 for c in h[1:])
    used = {expand(h) for h in re.findall(r"#[0-9a-fA-F]{3}\b(?![0-9a-fA-F])|#[0-9a-fA-F]{6}\b", text)}
    return sorted(h for h in used if h not in tokens)

AUTO_TYPES = {"min_links", "min_citations", "no_em_dash", "no_banned", "no_placeholders",
              "regex", "no_regex", "min_words", "max_words", "requires_sections", "appends_ledger", "contrast_claims", "json_valid", "xml_valid",
              "on_token_colours"}


def load_fixtures():
    out = []
    for f in sorted(glob.glob(f"{FIX_DIR}/*.json")):
        with open(f) as fh:
            out.append((f, json.load(fh)))
    return out


def fixture_for(skill):
    for path, fx in load_fixtures():
        if fx.get("skill") == skill:
            return path, fx
    return None, None


# ---- deterministic checks -------------------------------------------------

def _links(text):
    return re.findall(r"\[[^\]]+\]\(([^)]+)\)", text)


def _citations(text):
    # markdown-linked URLs and bare URLs, counted once each (a URL inside a
    # markdown link must not also count as a bare citation), trailing punctuation stripped.
    strip = lambda u: u.rstrip(").,;'\"")
    md = {strip(u) for u in _links(text)}
    bare = {strip(u) for u in re.findall(r"https?://\S+", text)}
    # Vault skills cite files, not URLs: `Company/strategy.md`, `Memory/kpi-ledger.md`.
    # Counting only URLs meant a pipeline review that traced every figure to a vault
    # path scored 0 citations against a fixture whose own note names those paths as
    # the citable sources. A backticked vault-relative path counts once, like a URL.
    paths = set(re.findall(r"`([A-Z][A-Za-z]*/[A-Za-z0-9{}._/-]+\.(?:md|json))`", text))
    return md | bare | paths


# A stated contrast ratio has to be true of the two colours it names. Design runs state many
# of them, and a judge recomputing each by hand is slow and easy to skip.
HEX_COLOUR = re.compile(r"#(?:[0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b")
RATIO = re.compile(r"(?<![\d.])(\d{1,2}(?:\.\d{1,2})?)\s*:\s*1(?![\d.])")
WCAG_BARS = {3.0, 4.5, 7.0}


def _luminance(h):
    h = h.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    ch = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    ch = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in ch]
    return 0.2126 * ch[0] + 0.7152 * ch[1] + 0.0722 * ch[2]


def _contrast(a, b):
    hi, lo = sorted((_luminance(a), _luminance(b)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


def _contrast_claims(text):
    """Every line naming exactly two colours and stating a ratio is recomputed. A WCAG bar
    (3, 4.5 or 7 to 1) on the same line is read as the bar, not the claim; a line whose only
    ratio is a bar is skipped, since "target 4.5:1" is not a claim about the pair."""
    checked, wrong = 0, []
    for line in text.splitlines():
        colours = list(dict.fromkeys(h.lower() for h in HEX_COLOUR.findall(line)))
        if len(colours) != 2:
            continue
        stated = [float(r) for r in RATIO.findall(line)]
        claims = [r for r in stated if r not in WCAG_BARS] or []
        if len(claims) != 1:
            continue
        true, said = _contrast(*colours), claims[0]
        checked += 1
        if abs(true - said) > max(0.1, 0.03 * true):
            wrong.append(f"{colours[0]} vs {colours[1]} stated {said:g}:1, is {true:.2f}:1")
    return checked, wrong


def run_auto_check(check, text):
    t = check["type"]
    if t == "on_token_colours":
        off = _off_token_colours(text)
        return (not off), ("all hex colours are in " + TOKEN_FILE) if not off else ("not in token file: " + ", ".join(off))
    if t == "xml_valid":
        # A sitemap or feed that does not parse is ignored by every crawler that reads it.
        import xml.etree.ElementTree as ET
        try:
            ET.fromstring(text.encode("utf-8"))
            return True, "parses as XML"
        except ET.ParseError as e:
            return False, f"does not parse: {e}"
    if t == "json_valid":
        # A file a tool imports (an .excalidraw scene, a sources.json) has to parse, or nothing downstream can read it.
        try:
            json.loads(text)
            return True, "parses as JSON"
        except ValueError as e:
            return False, f"does not parse: {e}"
    if t == "contrast_claims":
        checked, wrong = _contrast_claims(text)
        need = check.get("min_checked", 0)
        ok = not wrong and checked >= need
        msg = f"{checked} stated ratios recomputed" + (", all true" if not wrong else "; wrong: " + "; ".join(wrong))
        return ok, (msg if checked >= need else f"{msg}, fewer than {need} checkable")
    if t == "min_links":
        n = len(_links(text)); return n >= check["min"], f"{n} markdown links (min {check['min']})"
    if t == "min_citations":
        n = len(_citations(text)); return n >= check["min"], f"{n} citations (min {check['min']})"
    if t == "no_em_dash":
        n = text.count("\u2014"); return n == 0, f"{n} em-dashes"
    if t == "no_banned":
        hits = [w for w in BANNED if re.search(r"(?<!\w)" + re.escape(w) + r"(?!\w)", text, re.I)]
        return not hits, ("none" if not hits else f"banned: {hits}")
    if t == "no_placeholders":
        # Word-like markers match on word boundaries ("todo" must not fire on
        # "Mastodon"); bracket-style stubs stay substring matches.
        low = text.lower()
        hits = []
        for p in PLACEHOLDERS:
            if p.isalnum():
                if re.search(r"(?<!\w)" + re.escape(p) + r"(?!\w)", low):
                    hits.append(p)
            elif p in low:
                hits.append(p)
        # Inside code, fenced or inline, brackets and angle brackets are notation: a wireframe
        # labels a button with its token, "[button-ink]"; a critique names "the `<style>` block".
        # Found 2026-09-25 on a minimalist-ui spec and a taste critique.
        prose = re.sub(r"`[^`\n]*`", "", re.sub(r"(?ms)^```.*?^```", "", text))
        hits += [m.group(0) for m in BRACKET_SLOT.finditer(prose)]
        # A case that asks the output to flag something ("flag it for confirmation")
        # names the flag it expects in "allow", so the check does not fail the very
        # behavior the case's must list requires.
        allowed = {a.lower() for a in check.get("allow", [])}
        hits = [h for h in hits if h.lower() not in allowed]
        # When the case allows a kind of flag whose wording it cannot predict ("[needs source]",
        # "[source pending]"), it names the kind as a pattern.
        if check.get("allow_regex"):
            hits = [h for h in hits if not re.fullmatch(check["allow_regex"], h, re.I)]
        stubs = [] if _is_html(text, check.get("_path", "")) else ANGLE_STUB.findall(prose)
        if stubs:
            hits.extend(f"<{s}>" for s in dict.fromkeys(stubs))
        return not hits, ("none" if not hits else f"placeholders: {hits}")
    if t == "regex":
        flags = re.I if "i" in check.get("flags", "") else 0
        ok = re.search(check["pattern"], text, flags) is not None
        return ok, ("matched" if ok else f"missing pattern {check['pattern']!r}")
    if t == "no_regex":
        # The negative of `regex`: fails when the pattern IS present. Needed to assert absence,
        # such as a colour outside the brand tokens or a write a skill is forbidden to make.
        flags = re.I if "i" in check.get("flags", "") else 0
        m = re.search(check["pattern"], text, flags)
        return m is None, ("absent" if m is None else f"found {m.group(0)!r}")
    if t == "min_words":
        n = len(text.split()); return n >= check["min"], f"{n} words (min {check['min']})"
    if t == "max_words":
        n = len(text.split()); return n <= check["max"], f"{n} words (max {check['max']})"
    if t == "requires_sections":
        low = text.lower(); missing = [s for s in check["sections"] if s.lower() not in low]
        return not missing, ("all present" if not missing else f"missing: {missing}")
    if t == "appends_ledger":
        ok = re.search(r"\|.*\d{4}-\d{2}-\d{2}.*\|.*\|.*\|.*\|", text) is not None
        return ok, ("ledger row found" if ok else "no append-only ledger row")
    return False, f"unknown check type {t}"


# ---- commands -------------------------------------------------------------

def cmd_validate():
    fixtures = load_fixtures()
    if not fixtures:
        print("EVAL FAIL: no fixtures in evals/fixtures/"); return 1
    bad = 0
    seen_ids = {}
    cases_total = 0
    for path, fx in fixtures:
        skill = fx.get("skill")
        if not isinstance(skill, str) or not skill:
            print(f"EVAL FAIL: {path} missing 'skill'"); bad += 1; continue
        if not os.path.isfile(f"skills/{skill}/SKILL.md"):
            print(f"EVAL FAIL: {path} targets skills/{skill}/ which does not exist"); bad += 1
        cases = fx.get("cases")
        if not isinstance(cases, list) or not cases:
            print(f"EVAL FAIL: {path} has no cases"); bad += 1; continue
        for c in cases:
            cases_total += 1
            cid = c.get("id")
            if not cid:
                print(f"EVAL FAIL: {path} a case is missing 'id'"); bad += 1; continue
            if cid in seen_ids:
                print(f"EVAL FAIL: duplicate case id '{cid}' in {path} and {seen_ids[cid]}"); bad += 1
            seen_ids[cid] = path
            for key in ("input", "must", "auto_checks", "dimensions"):
                if key not in c:
                    print(f"EVAL FAIL: case '{cid}' missing '{key}'"); bad += 1
            for ch in c.get("auto_checks", []):
                if ch.get("type") not in AUTO_TYPES:
                    print(f"EVAL FAIL: case '{cid}' bad auto-check type {ch.get('type')!r}"); bad += 1
                    continue
                need = {"min_links": ["min"], "min_citations": ["min"], "regex": ["pattern"],
                        "no_regex": ["pattern"],
                        "min_words": ["min"], "max_words": ["max"], "requires_sections": ["sections"]}
                for p in need.get(ch["type"], []):
                    if p not in ch:
                        print(f"EVAL FAIL: case '{cid}' auto-check {ch['type']} missing '{p}'"); bad += 1
            # A case may ship the files its request names, written into a copy of the vault
            # before the run, so the input is in the repo and the vault itself stays unchanged.
            # setup_appends adds text to the end of a file the vault already has (a planted ledger row).
            for field in ("setup_files", "setup_appends"):
                sf = c.get(field, {})
                if not isinstance(sf, dict) or any(not isinstance(k, str) or not isinstance(v, str) or k.startswith("/") or ".." in k.split("/") for k, v in sf.items()):
                    print(f"EVAL FAIL: case '{cid}' {field} must map vault-relative paths to text"); bad += 1
            if c.get("vault", "solo-vault") not in ("solo-vault", "team-vault", "agency-vault", "none"):
                print(f"EVAL FAIL: case '{cid}' vault must be solo-vault, team-vault, agency-vault or none"); bad += 1
            for rel in c.get("setup_appends", {}):
                if c.get("vault", "solo-vault") == "none" or not os.path.isfile(f"examples/{c.get('vault', 'solo-vault')}/{rel}"):
                    print(f"EVAL FAIL: case '{cid}' setup_appends names {rel}, which its vault does not have"); bad += 1
            for d in c.get("dimensions", []):
                if "name" not in d or "desc" not in d:
                    print(f"EVAL FAIL: case '{cid}' a dimension is missing name/desc"); bad += 1
    # No new skill without a test case. On 2026-09-24, 101 of 117 skills had no fixture,
    # and 32 skills in four whole groups had none at all. Backfilling that is a campaign;
    # this stops the number growing. Every skill that was not in the baseline tag must
    # ship a fixture in the same change. With no tags visible this fails rather than
    # passing unchecked, the same rule the version check follows.
    import subprocess
    baseline = "v2.0.0-alpha.8"
    covered = {fx.get("skill") for _, fx in fixtures}
    tags = subprocess.run(["git", "tag", "--list", baseline], capture_output=True, text=True).stdout.split()
    if not tags:
        print(f"EVAL FAIL: baseline tag {baseline} not visible, so new skills cannot be told apart; fetch tags"); bad += 1
    else:
        at_base = subprocess.run(["git", "ls-tree", "-d", "--name-only", baseline, "skills/"],
                                 capture_output=True, text=True).stdout.split()
        at_base = {x.split("/", 1)[1] for x in at_base}
        new = sorted({p.split("/")[1] for p in glob.glob("skills/*/SKILL.md")} - at_base)
        for slug in new:
            if slug not in covered:
                print(f"EVAL FAIL: skills/{slug}/ is new since {baseline} and ships no evals/fixtures/ case"); bad += 1
    if bad:
        print(f"Eval corpus check FAILED ({bad})."); return 1
    print(f"Eval corpus check passed: {len(fixtures)} fixtures, {cases_total} cases, all point at real skills; "
          f"every skill added since {baseline} ships a case.")
    return 0


def cmd_checklist(skill):
    path, fx = fixture_for(skill)
    if not fx:
        print(f"no fixture for {skill}"); return 1
    for c in fx["cases"]:
        print(f"\n## {c['id']}")
        print(f"input: {c['input']}\n")
        print("MUST (pass or fail):")
        for m in c["must"]:
            print(f"  [ ] {m}")
        print("\nAUTO-CHECKS (run: scripts/eval.py score):")
        for ch in c["auto_checks"]:
            print(f"  - {ch['id']} ({ch['type']})")
        n = len(c["dimensions"])
        print(f"\nJUDGE DIMENSIONS ({n} of them, 0 to 5 each, max {n * 5}). Score EVERY one:")
        for d in c["dimensions"]:
            print(f"  [ _ ] {d['name']}: {d['desc']}")
        print(f"  -> total is out of {n * 5}, not a fixed 25. Count them from the fixture, never assume.")
    return 0


def cmd_score(skill, output_path, case_id=None):
    path, fx = fixture_for(skill)
    if not fx:
        print(f"no fixture for {skill}"); return 1
    case = next((c for c in fx["cases"] if c["id"] == case_id), None) if case_id else fx["cases"][0]
    if not case:
        print(f"no case {case_id} for {skill}"); return 1
    if not os.path.isfile(output_path):
        print(f"output file not found: {output_path}"); return 1
    text = open(output_path).read()
    passed = 0
    rows = []
    for ch in case["auto_checks"]:
        ch = {**ch, "_path": output_path}
        ok, detail = run_auto_check(ch, text)
        passed += 1 if ok else 0
        rows.append((ch["id"], "PASS" if ok else "FAIL", detail))
    total = len(case["auto_checks"])
    print(f"\nauto-score {skill} / {case['id']}: {passed}/{total}")
    for cid, verdict, detail in rows:
        print(f"  {verdict:4} {cid}: {detail}")
    print("\nJudge dimensions still to score (0 to 5, manual):")
    for d in case["dimensions"]:
        print(f"  - {d['name']}")
    # append to the scorecard. The output column names the run, not a machine
    # path: rows were landing with /private/tmp/... scratchpad paths in committed
    # evidence, which nobody can follow and which leak a local layout.
    os.makedirs(os.path.dirname(SCORECARD), exist_ok=True)
    # The output column carries the basename plus eight hex characters of the file's
    # SHA-1, so two different runs of one case on one day with the same score are two
    # rows. Without it, a re-run after a skill fix was refused as a duplicate of the run
    # before the fix, which is the one comparison the row exists to make.
    import hashlib
    digest = hashlib.sha1(text.encode("utf-8", "replace")).hexdigest()[:8]
    line = f"| {date.today().isoformat()} | {skill} | {case['id']} | {passed}/{total} | {os.path.basename(output_path)}@{digest} |\n"
    # An exact duplicate carries no information. Re-scoring the same output on a
    # later date is a new row (the date differs); scoring it twice in one sitting
    # is not, and it inflated the run count by two before this check existed.
    if os.path.isfile(SCORECARD) and line in open(SCORECARD).read():
        print(f"\nnot appended: an identical row is already in {SCORECARD}")
        return 0
    if not os.path.isfile(SCORECARD):
        with open(SCORECARD, "w") as fh:
            fh.write("# Eval scorecard\n\n")
            fh.write("Auto-check pass rate per recorded run. Judge dimension scores are tracked alongside, by hand. Append-only.\n\n")
            fh.write("| date | skill | case | auto-checks | output |\n")
            fh.write("|------|-------|------|-------------|--------|\n")
    with open(SCORECARD, "a") as fh:
        fh.write(line)
    print(f"\nappended to {SCORECARD}")
    return 0


def main():
    args = sys.argv[1:]
    cmd = args[0] if args else "validate"
    if cmd == "validate":
        return cmd_validate()
    if cmd == "checklist" and len(args) >= 2:
        return cmd_checklist(args[1])
    if cmd == "score" and len(args) >= 3:
        case_id = args[3] if len(args) >= 4 else None
        return cmd_score(args[1], args[2], case_id)
    print(__doc__); return 1


if __name__ == "__main__":
    sys.exit(main())
