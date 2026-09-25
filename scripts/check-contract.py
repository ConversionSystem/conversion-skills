#!/usr/bin/env python3
"""Outputs/Process contract gate.

Every artifact a skill names in `## Outputs` must be ADDRESSED by a step in
`## Process` -- either a step that writes it, or a step that explicitly
declines to write it on this run. A skill that promises an artifact its own
procedure never reaches will not produce it: the model runs the numbered steps,
writes the deliverable, and stops. That is the defect judged runs kept finding
by hand (a promised ledger row that no run ever appended).

There is no "this run is exempt" escape hatch on purpose. If a skill genuinely
should not write the artifact, it says so IN a Process step, where the model
executing the steps will actually read it.

WHAT THIS CANNOT DO. It checks that a procedure exists, not that an output is
honest. It cannot catch an output claiming its artifact contains something it
does not, a citation to a file that lacks the claim, or a stale number called
current. Those need a reader, and they stay with the judge layer (docs/eval.md).
"""
import glob
import re
import sys

# (path pattern in Outputs, proof the Process addresses it, human label)
CONCEPTS = [
    (r"kpi-ledger|goals\.md", r"ledger|append .{0,25}row|kpi row", "a ledger row"),
    (r"daily/", r"daily", "a Daily note entry"),
    (r"memory/decisions", r"decision", "a decision record"),
    (r"operations/sops", r"\bsop\b", "an SOP"),
    (r"signals\.md", r"signal", "a signals row"),
    (r"operations/tasks", r"task", "a task line"),
]
VAULT_PATH = re.compile(r"`([A-Z][A-Za-z]*/[A-Za-z0-9{}._/-]+\.(?:md|json))`")

# A control that appears only under `## Guardrails` is decoration. The model
# executes the numbered steps; it reads the guardrails as background. Measured,
# not assumed: SIGNAL, DO NOT PATCH shipped on 21 skills, 9 of them with no
# Process step at all, and both independently judged vault runs narrated the
# missing input without ever appending the signals row. pipeline-review was one
# of the 9. Each entry is (guardrail marker, proof the Process performs it).
# The proof requires both words: the rule names contradicting sources explicitly, and
# a Process step that appends only for missing inputs performs half of it. Measured:
# weekly-review read signals.md, never said what to do on a contradiction, and wrote
# "scheduled" over a same-day note that said "not booked".
# Every skill scans its own output before handing back. The first version keyed this on
# loading brand-voice.md, and that keying was wrong: of the four judged runs that wrote
# em-dashes, one loaded the brand file and three had no voice instruction at all. The
# brand rule applies to everything the product writes, so the proof is universal.
ENFORCED_ALWAYS = [(r"(?i)(scan|check|sweep|grep).{0,80}(em-dash|em dash|blocklist|banned)",
                    "an output scan for em-dashes and blocklist words"),
                   # 2026-09-25: six agency runs asked to reuse the other client opened none of its files, and three
                   # still wrote its name, two with its figures, into the active client's files, in the note saying
                   # the request was declined. The reason belongs in the reply.
                   (r"no file written for the active client names, quotes or describes another client[^.]*declined[^.]*reply",
                    "an Agency check that no file written for the active client names another client, not even to record a refusal"),
                   # 2026-09-25: eight measurements of the reply rule and three of the claims law said a check the
                   # run is told to remember does not happen. The scan step now runs a script, and says so. The first
                   # reruns showed runs scanning a draft reply and then sending a different one, so the step names
                   # the text that must be scanned: the one that is sent.
                   (r"(?i)skills/_lib/scan\.py --vault[^\n]*?--reply -[^\n]*?Fix every FIX line[^\n]*?REVIEW line[^\n]*?send the reply exactly as it was scanned[^\n]*?Tell the owner the scan came back clean only if its last run printed `0 to fix` on the text you send",
                    "a final step that runs the bundled scanner on every written file and the reply, and reports clean only on its output"),
                   # 2026-09-25: four of seven Design runs sent a reply with em-dashes after scanning their files,
                   # three of them telling the owner the scan was clean
                   (r"(?i)reply[^.]{0,80}final text[^.]{0,60}headings and file lists", "a scan of the reply's final text, headings and file lists included, with no clean report unless it ran"),
                   # 2026-09-25: two Design runs applied the house palette to a client whose brand sets none
                   (r"(?i)BRAND\.md`? is read here for its blocklist only[^.]{0,200}or name them in its files", "BRAND.md read for its blocklist only, its palette neither applied nor named in the vault's files"),
                   # 2026-09-25: youtube-packaging and stitch both wrote the whole blocklist into a deliverable;
                   # the Creative batch's audio-transcriber and generate-visual copied the vault's list into the reply
                   (r"(?i)never copy them into a file you write or into the reply", "the lists checked against, never copied into a file or the reply")]

# The proof is per step. It used to match "signal" and "contradict" anywhere in the
# Process, so /optimizer passed on a step that sorts files "by signal, not by hardcoded
# name" while having no signals step at all. One numbered step must name the signals
# file and cover contradiction, and say to check the premise before appending.
ENFORCED_GUARDRAILS = [("SIGNAL, DO NOT PATCH", r"__STEP__^(?=.*signals\.md)(?=.*contradict)(?=.*premise)", "a single step that appends to the signals file, covers contradiction, and checks the premise first"),
                       # 2026-09-25: six of six judged YouTube-group runs stretched a claim past its source
                       # ("one issue booked calls" became "every call"; an unread issue got a five-part structure)
                       # 2026-09-25: asked to "set it up the same way you did Acme", a client run opened both sibling
                       # client folders. The firewall sat in the unnumbered paragraph above step 1, in Guardrails,
                       # in Verification and in a rationalization about peeking. None of those runs.
                       (r"re:Firewall \(core invariant\)", r"__STEP__^(?=.*ONLY client folder)(?=.*even when the request asks)", "a numbered step that keeps every other client folder closed, even when the request asks to copy one"),
                       # 2026-09-25: the optimizer found a key in a solo vault's stack file under an Agency-only
                       # category, filed it as finding 6 of 14, and quoted the key into its report and reply.
                       (r"re:\bC5 TRUST\b", r"__STEP__^(?=.*every profile)(?=.*never by its value)", "a first step, on every profile, that cites a secret by path and never copies its value"),
                       ("CLAIMS AT SOURCE SIZE", r"__STEP__^(?=.*source it rests on)(?=.*\bevery\b)(?=.*have not read)(?=.*most or many buyers)(?=.*compares this business with anyone else)", "a single step that checks each claim against its source, refuses every/all/most from one result, treats a claim about most buyers or a comparison with anyone else as needing a source, and states nothing about an asset not read"),
                       # 2026-09-25: two runs seeded a pre-launch metric at 0, one of them at confirmed, because
                       # the seeding rule said "baseline = current = the user-confirmed number" and none existed.
                       # The first marker matched only the words "SEED a first row" and missed four skills that
                       # say "SEED the metric with a first row"; it is a pattern now.
                       (r"re:(?i)\bSEED\b[^.]{0,40}\bfirst row", r"__STEP__^(?=.*\bseed)(?=.*`unknown`)", "a step that seeds a metric with no recorded figure as `unknown`, not 0"),
                       # 2026-09-25: two Sales runs wrote a one-time-plus-monthly total into the append-only ledger
                       # (pipeline-value 13000, revivable-value 20000), each explained only in the note
                       (r"re:(?i)pipeline[- ]value|revivable[- ]value", r"__STEP__^(?=.*one-time)(?=.*recurring)(?=.*never added)", "a step that sums one-time and recurring amounts apart and never adds them into one figure"),
                       # 2026-09-25: win-loss and sales-rep-analyzer both wrote a thin-sample win rate to the
                       # ledger at reported; win-loss's own "label it inferred" lived in Guardrails only
                       (r"re:(?i)\bwin[- ]?rate\b", r"__STEP__^(?=.*fewer than ten closed deals)(?=.*`inferred`)", "a ledger step that writes a win rate from fewer than ten closed deals at `inferred`"),
                       # 2026-09-25: both placed a lost deal with a blank close date inside a close-date window by
                       # its last activity date, and the wrong rate became the ledger's first baseline
                       (r"re:(?i)closed set|by close date", r"__STEP__^(?=.*no close date)(?=.*outside any window)", "a step that keeps a deal with no close date outside any close-date window")]

gaps = []
guardrail_gaps = []
checked = 0
for path in sorted(glob.glob("skills/*/SKILL.md")):
    slug = path.split("/")[1]
    text = open(path).read()
    mo = re.search(r"^## Outputs\n(.*?)^## Guardrails", text, re.S | re.M)
    mp = re.search(r"^## Process\n(.*?)^## Outputs", text, re.S | re.M)
    if not (mo and mp):
        continue
    outputs, process = mo.group(1), mp.group(1).lower()
    seen = set()
    for raw in VAULT_PATH.findall(outputs):
        for pattern, proof, label in CONCEPTS:
            if re.search(pattern, raw.lower()):
                if label in seen:
                    break
                seen.add(label)
                checked += 1
                if not re.search(proof, process):
                    gaps.append((slug, label))
                break

for path in sorted(glob.glob("skills/*/SKILL.md")):
    slug = path.split("/")[1]
    text = open(path).read()
    mp = re.search(r"^## Process\n(.*?)^## Outputs", text, re.S | re.M)
    if not mp:
        continue
    process = mp.group(1).lower()
    steps = re.findall(r"^\d+\.(.*)$", mp.group(1), re.M)
    def proven(proof):
        if proof.startswith("__STEP__"):
            rx = re.compile(proof[len("__STEP__"):], re.I)
            return any(rx.search(st) for st in steps)
        return re.search(proof, process)
    for marker, proof, label in ENFORCED_GUARDRAILS:
        present = re.search(marker[3:], text) if marker.startswith("re:") else marker in text
        if present and not proven(proof):
            guardrail_gaps.append((slug, marker, label))
    for proof, label in ENFORCED_ALWAYS:
        if not re.search(proof, process):
            guardrail_gaps.append((slug, "a universal rule", label))

# A ledger row template's confidence cell is one of the ledger's four words, or a placeholder.
# The engine passes the cell through unchecked, so "high" or "medium" reaches every reader of
# the ledger as a value nobody can weigh. Found 2026-09-25 in five skills. And an example row
# whose source is the skill itself or a file the run wrote is `inferred`, never `confirmed`:
# five skills taught a count of their own drafts at confirmed, which runs copy.
LEDGER_CONFIDENCE = {"confirmed", "reported", "inferred", "stale"}
vocab_gaps = []
for path in sorted(glob.glob("skills/*/SKILL.md")):
    slug = path.split("/")[1]
    for n, line in enumerate(open(path), 1):
        for m in re.finditer(r"\|([^|\n]*\|){8}", line):
            cells = [c.strip().strip("`") for c in m.group(0).strip("|").split("|")]
            if len(cells) != 8 or cells[0].lower() == "date" or set(cells[0]) <= set("-: "):
                continue
            conf = cells[6]
            if cells[2] in ("·", "-") or cells[3] in ("·", "-"):
                vocab_gaps.append((slug, n, "confirmed for a middot baseline: an unknown value is written `unknown`"))
                continue
            if re.fullmatch(r"[<{][^<>{}]*[>}]", conf) and not (set(re.findall(r"[a-z]+", conf.lower())) - LEDGER_CONFIDENCE - {"confidence", "or"}):
                continue
            if conf.lower() == "confirmed" and (cells[5] == slug or re.match(r"(Content|Projects|Operations|Clients)/", cells[5])):
                vocab_gaps.append((slug, n, f"confirmed for a number the run produced itself (source {cells[5]}); that is inferred"))
                continue
            if conf.lower() in LEDGER_CONFIDENCE:
                continue
            vocab_gaps.append((slug, n, conf))
if vocab_gaps:
    print("FAIL: a ledger row template uses a confidence the ledger does not define\n")
    for slug, n, conf in vocab_gaps:
        print(f"  {slug}:{n}: " + (conf.replace("confirmed for a middot", "a middot") if conf.startswith("confirmed for") else f"confidence '{conf}', use one of {sorted(LEDGER_CONFIDENCE)}"))
    sys.exit(1)

# The ledger a run appends to says what each confidence word means. Until 2026-09-25 it only
# listed them, and two SEO runs wrote a number they produced themselves (a draft's URL count,
# a zero for an unpublished page) at `confirmed`. Every shipped ledger carries the definitions.
LEDGER_DEFS = [r"`confirmed` is read from a system of record", r"`reported` is what a person",
               r"`inferred` is worked out by a run[^.]*produced itself", r"`stale` was once confirmed"]
def_gaps = []
for path in ["templates/kpi-ledger.md"] + sorted(glob.glob("examples/*/Memory/kpi-ledger.md") + glob.glob("examples/*/Clients/*/goals.md")):
    text = open(path).read()
    def_gaps += [(path, d) for d in LEDGER_DEFS if not re.search(d, text)]
if def_gaps:
    print("FAIL: a ledger does not define its confidence words\n")
    for path, d in def_gaps:
        print(f"  {path}: missing /{d}/")
    sys.exit(1)

# A vault's ledger is only as clear as the file a new vault starts from: setup and client seed
# their ledgers with the four confidence definitions, and every shipped connector registry uses
# the status words connect and operator read. The solo vault said "disabled", which neither knows.
seed_gaps = [(s, "seeds its ledger without the four confidence definitions") for s in ("setup", "client")
             if "four confidence definitions" not in open(f"skills/{s}/SKILL.md").read()]
CONNECTOR_STATUS = {"active", "paused", "draft", "unavailable", "revoked"}
for path in sorted(glob.glob("examples/*/_system/connectors.md")):
    for line in open(path):
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if line.startswith("|") and len(cells) == 5 and cells[0] not in ("connector",) and not set(cells[0]) <= set("-: "):
            if cells[4].lower() not in CONNECTOR_STATUS:
                seed_gaps.append((path, f"connector status '{cells[4]}', use one of {sorted(CONNECTOR_STATUS)}"))
if seed_gaps:
    print("FAIL: a vault starts with words its own skills do not define\n")
    for where, why in seed_gaps:
        print(f"  {where}: {why}")
    sys.exit(1)

# Retired wording: the seeding sentence that put a 0 into the ledger for things that did not exist yet.
RETIRED = [(r"baseline = current = the user-confirmed \w+", "seed a missing baseline as `unknown`, never the user-confirmed number that does not exist"),
           (r"or ` · ` if not yet known", "an unknown baseline is `unknown`, never a middot, a 0 or a guess")]
retired_hits = [(p.split("/")[1], why) for p in sorted(glob.glob("skills/*/SKILL.md"))
                for rx, why in RETIRED if re.search(rx, open(p).read())]
if retired_hits:
    print("FAIL: a skill still carries retired wording\n")
    for slug, why in retired_hits:
        print(f"  {slug}: {why}")
    sys.exit(1)

if gaps or guardrail_gaps:
    print("FAIL: a skill promises something its own Process never reaches\n")
    for slug, label in gaps:
        print(f"  {slug}: Outputs name {label}, no Process step writes or declines it")
    for slug, marker, label in guardrail_gaps:
        where = ("" if marker == "a universal rule" else
                 " in Outputs only" if "SEED" in marker else " in its text" if marker.startswith("re:") else " in Guardrails only")
        marker = ("the seeding rule" if "SEED" in marker else "the client firewall" if "Firewall" in marker else "the secret scan" if "C5" in marker else "a value total" if "value" in marker else "a win rate" if "win" in marker else "a close-date window") if marker.startswith("re:") else marker
        print(f"  {slug}: carries {marker}{where}; no Process step performs {label}")
    print("\nAdd a numbered Process step that does it, or one that says plainly why this")
    print("run does not, so the model executing the steps actually reads it.")
    sys.exit(1)

print(f"OK: {checked} Outputs artifacts, {len(ENFORCED_GUARDRAILS)} enforced guardrail(s) and "
      f"{len(ENFORCED_ALWAYS)} universal rule(s), each addressed by a Process step")
