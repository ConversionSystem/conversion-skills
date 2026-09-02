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
# A file the Process loads is an input; nothing about loading it checks the output.
# Measured: 81 skills said "load brand-voice.md first" and 5 scanned their own output.
# Four of five judged runs that loaded it wrote em-dashes; the one that wrote none was
# the one whose contract told it to check. (marker anywhere in the skill, proof in Process)
ENFORCED_LOADS = [(r"brand-voice\.md", r"(?i)(scan|check|sweep|grep).{0,80}(em-dash|em dash|blocklist|banned)",
                   "an output scan for em-dashes and blocklist words")]

ENFORCED_GUARDRAILS = [("SIGNAL, DO NOT PATCH", r"(?s)signal.*contradict|contradict.*signal", "the signals append, including for contradicting sources")]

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
    for marker, proof, label in ENFORCED_GUARDRAILS:
        if marker in text and not re.search(proof, process):
            guardrail_gaps.append((slug, marker, label))
    for marker, proof, label in ENFORCED_LOADS:
        if re.search(marker, text) and not re.search(proof, process):
            guardrail_gaps.append((slug, f"a load of {marker.replace(chr(92), '')}", label))

if gaps or guardrail_gaps:
    print("FAIL: a skill promises something its own Process never reaches\n")
    for slug, label in gaps:
        print(f"  {slug}: Outputs name {label}, no Process step writes or declines it")
    for slug, marker, label in guardrail_gaps:
        where = "" if marker.startswith("a load of") else " in Guardrails only"
        print(f"  {slug}: carries {marker}{where}; no Process step performs {label}")
    print("\nAdd a numbered Process step that does it, or one that says plainly why this")
    print("run does not, so the model executing the steps actually reads it.")
    sys.exit(1)

print(f"OK: {checked} Outputs artifacts, {len(ENFORCED_GUARDRAILS)} enforced guardrail(s) and "
      f"{len(ENFORCED_LOADS)} enforced load(s), each addressed by a Process step")
