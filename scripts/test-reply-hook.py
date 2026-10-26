#!/usr/bin/env python3
"""The reply check (hooks/reply-check.py) sends a vault run's final message back once when it breaks a rule,
and stays out of every other session."""
import json, shutil, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HOOK = ROOT / "hooks" / "reply-check.py"
DASH = "—"
failures = []

def run(event):
    p = subprocess.run([sys.executable, str(HOOK)], input=json.dumps(event), capture_output=True, text=True)
    return p.returncode, p.stderr

def expect(name, cond, detail=""):
    if not cond:
        failures.append(name)
        print(f"FAIL {name}\n{detail}")

tmp = Path(tempfile.mkdtemp())
try:
    vault = tmp / "vault"; shutil.copytree(ROOT / "examples" / "solo-vault", vault)
    (tmp / "elsewhere").mkdir()
    dirty = f"Done {DASH} the plan is written. We unlock growth. Key: sk_live_abcdefghijklmnop"

    code, err = run({"hook_event_name": "Stop", "cwd": str(vault), "stop_hook_active": False, "last_assistant_message": dirty})
    expect("vault reply with hits is sent back", code == 2 and "em-dash" in err and "house blocklist" in err and "secret" in err, err)
    expect("the credential is never repeated", "sk_live" not in err, err)

    code, err = run({"hook_event_name": "Stop", "cwd": str(vault / "Projects"), "stop_hook_active": False, "last_assistant_message": dirty})
    expect("found from a folder inside the vault", code == 2, err)

    code, err = run({"hook_event_name": "Stop", "cwd": str(vault), "stop_hook_active": True, "last_assistant_message": dirty})
    expect("sent back once only", code == 0 and not err, err)

    code, err = run({"hook_event_name": "Stop", "cwd": str(tmp / "elsewhere"), "stop_hook_active": False, "last_assistant_message": dirty})
    expect("outside a vault it does nothing", code == 0 and not err, err)

    code, err = run({"hook_event_name": "Stop", "cwd": str(vault), "stop_hook_active": False,
                     "last_assistant_message": "Done. The plan is in Projects/seo-plan-2026-06-19/final/plan.md."})
    expect("a clean reply passes", code == 0 and not err, err)

    code, err = run({"hook_event_name": "Stop", "cwd": str(vault), "stop_hook_active": False,
                     "last_assistant_message": 'I checked for "synergy" and "ninja": none in the post.'})
    expect("the vault's avoid list copied into a reply is sent back", code == 2 and "vault avoid list" in err, err)

    t = tmp / "t.jsonl"
    t.write_text(json.dumps({"message": {"role": "assistant", "content": [{"type": "text", "text": "early"}]}}) + "\n" +
                 json.dumps({"message": {"role": "assistant", "content": [{"type": "text", "text": f"final {DASH} reply"}]}}) + "\n")
    code, err = run({"hook_event_name": "Stop", "cwd": str(vault), "stop_hook_active": False, "transcript_path": str(t)})
    expect("falls back to the transcript's last message", code == 2 and "line 1: em-dash" in err, err)

    code, err = run({"hook_event_name": "Stop", "cwd": str(vault)})
    expect("no message, no action", code == 0, err)
    p = subprocess.run([sys.executable, str(HOOK)], input="not json", capture_output=True, text=True)
    expect("bad input never blocks", p.returncode == 0, p.stderr)

    hooks = json.load(open(ROOT / "hooks" / "hooks.json"))
    cmd = hooks["hooks"]["Stop"][0]["hooks"][0]["command"]
    expect("hooks.json runs this script from the plugin root", "${CLAUDE_PLUGIN_ROOT}/hooks/reply-check.py" in cmd, cmd)
finally:
    shutil.rmtree(tmp)

if failures:
    print(f"test-reply-hook: {len(failures)} failed"); sys.exit(1)
print("test-reply-hook: OK (sends a vault reply back once, never repeats a secret, silent outside a vault and on the second stop)")
