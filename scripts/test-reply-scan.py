#!/usr/bin/env python3
"""The Stop hook scans the last assistant message, after any rewrite of an earlier draft."""
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HOOK = ROOT / ".claude" / "hooks" / "reply-scan.py"

failures = []


def expect(name, cond, out):
    if not cond:
        failures.append(name)
        print(f"FAIL {name}\n{out}")


def write_transcript(path, texts):
    lines = []
    for text in texts:
        lines.append(json.dumps({
            "type": "assistant",
            "message": {"role": "assistant", "content": [{"type": "text", "text": text}]},
        }))
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def invoke(cwd, transcript, session, raw=None):
    payload = {
        "session_id": session,
        "transcript_path": str(transcript),
        "cwd": str(cwd),
        "hook_event_name": "Stop",
        "stop_hook_active": False,
    }
    proc = subprocess.run(
        [sys.executable, "-I", str(HOOK)],
        input=raw if raw is not None else json.dumps(payload),
        capture_output=True,
        text=True,
    )
    return proc.returncode, proc.stdout


def blocked(out):
    return '"decision": "block"' in out


def clear(session):
    """A leftover counter from an earlier run must not change this run."""
    path = Path(tempfile.gettempdir()) / ("cs-reply-scan-" + session + ".count")
    path.unlink(missing_ok=True)


tmp = Path(tempfile.mkdtemp())
try:
    solo = ROOT / "examples" / "solo-vault"
    transcript = tmp / "t.jsonl"

    write_transcript(transcript, ["Clean draft.", "Done \u2014 shipped."])
    clear("rewrite-dirty")
    code, out = invoke(solo, transcript, "rewrite-dirty")
    expect("scans the reply after the rewrite", code == 0 and blocked(out) and "em-dash" in out, out)

    write_transcript(transcript, ["Done \u2014 shipped.", "The draft is ready."])
    clear("rewrite-clean")
    code, out = invoke(solo, transcript, "rewrite-clean")
    expect("a cleaned final reply is allowed", code == 0 and not blocked(out), out)

    write_transcript(transcript, ["Most teams lack a writer."])
    clear("review-only")
    code, out = invoke(solo, transcript, "review-only")
    expect("a review alone does not block", code == 0 and not blocked(out), out)

    write_transcript(transcript, ["We unlock the draft."])
    clear("blocklist")
    code, out = invoke(solo, transcript, "blocklist")
    expect("house blocklist in the sent reply blocks", code == 0 and blocked(out) and "unlock" in out, out)

    (tmp / "garbage.jsonl").write_text("this is not json\n", encoding="utf-8")
    code, out = invoke(solo, tmp / "garbage.jsonl", "garbage")
    expect("unparsed transcript does not block", code == 0 and not blocked(out), out)

    code, out = invoke(solo, transcript, "bad-stdin", raw="not json")
    expect("bad hook input does not block", code == 0 and not blocked(out), out)

    code, out = invoke(ROOT, transcript, "no-vault")
    expect("a directory with no vault does not block", code == 0 and not blocked(out), out)

    one = tmp / "one-client"
    (one / "Company").mkdir(parents=True)
    (one / "Company" / "brand.md").write_text("Words to avoid: ninja.\n", encoding="utf-8")
    (one / "Clients" / "onlyco" / "context").mkdir(parents=True)
    (one / "Clients" / "onlyco" / "context" / "offers.md").write_text("Lease from $1,900/mo.\n", encoding="utf-8")
    write_transcript(transcript, ["Lease for $1,900 a month."])
    clear("one-client")
    code, out = invoke(one, transcript, "one-client")
    expect("one client applies from-price on the reply", code == 0 and blocked(out) and "price without" in out, out)

    two = tmp / "two-clients"
    shutil.copytree(one, two)
    (two / "Clients" / "otherco" / "context").mkdir(parents=True)
    (two / "Clients" / "otherco" / "context" / "offers.md").write_text("Lease from $9,999/mo.\n", encoding="utf-8")
    clear("two-clients")
    code, out = invoke(two, transcript, "two-clients")
    expect("two clients do not guess a from-price", code == 0 and not blocked(out), out)

    write_transcript(transcript, ["Done \u2014 one.", "Done \u2014 two.", "Done \u2014 three."])
    clear("cap")
    c1, o1 = invoke(solo, transcript, "cap")
    c2, o2 = invoke(solo, transcript, "cap")
    c3, o3 = invoke(solo, transcript, "cap")
    expect("blocks twice then allows", c1 == c2 == c3 == 0 and blocked(o1) and blocked(o2) and not blocked(o3), o1 + o2 + o3)

    copied = tmp / "bare" / ".claude" / "hooks"
    copied.mkdir(parents=True)
    shutil.copy(HOOK, copied / "reply-scan.py")
    write_transcript(transcript, ["Done \u2014 shipped."])
    proc = subprocess.run(
        [sys.executable, "-I", str(copied / "reply-scan.py")],
        input=json.dumps({
            "session_id": "bare",
            "transcript_path": str(transcript),
            "cwd": str(solo),
            "hook_event_name": "Stop",
        }),
        capture_output=True,
        text=True,
    )
    expect("missing scanner does not block", proc.returncode == 0 and not blocked(proc.stdout), proc.stdout)
finally:
    shutil.rmtree(tmp)

if failures:
    print(f"test-reply-scan: {len(failures)} failed")
    sys.exit(1)
print("test-reply-scan: OK (final reply, reviews, vault, client, cap, missing scanner)")
