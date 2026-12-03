#!/usr/bin/env python3
"""The secret-file hook denies reads and writes of secret files, and allows ordinary files."""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HOOK = ROOT / ".claude" / "hooks" / "security-blocklist.py"

failures = []


def run(payload):
    proc = subprocess.run(
        [sys.executable, "-I", str(HOOK)],
        input=json.dumps(payload),
        capture_output=True,
        text=True,
    )
    return proc.returncode, proc.stdout


def expect(name, cond, out):
    if not cond:
        failures.append(name)
        print(f"FAIL {name}\n{out}")


def tool(name, tool_input):
    return {"tool_name": name, "tool_input": tool_input, "cwd": str(ROOT)}


def denied(out):
    return '"permissionDecision": "deny"' in out and "secret-read" in out


# Writes of secret files are blocked. Example files stay allowed.
for name, path in (
    ("Write", ".env"),
    ("Edit", ".env.local"),
    ("NotebookEdit", ".dev.vars"),
    ("Write", ".envrc"),
):
    key = "notebook_path" if name == "NotebookEdit" else "file_path"
    code, out = run(tool(name, {key: "/tmp/proj/" + path}))
    expect(f"{name} {path} denied", code == 0 and denied(out), out)

code, out = run(tool("MultiEdit", {"file_path": "notes.md", "edits": [{"file_path": "/tmp/proj/.env"}]}))
expect("MultiEdit of .env denied", code == 0 and denied(out), out)

code, out = run(tool("Write", {"file_path": "/tmp/proj/.env.example", "content": "KEY="}))
expect(".env.example write allowed", code == 0 and out.strip() == "", out)

code, out = run(tool("Edit", {"file_path": "/tmp/proj/SKILL.md", "old_string": "a", "new_string": "b"}))
expect("ordinary Edit allowed", code == 0 and out.strip() == "", out)

code, out = run(tool("Read", {"file_path": "/tmp/proj/.env"}))
expect("Read .env still denied", code == 0 and denied(out), out)

code, out = run(tool("Grep", {"path": "/tmp/proj", "glob": ".env*"}))
expect("Grep .env still denied", code == 0 and denied(out), out)

code, out = run(tool("Bash", {"command": "cat .env"}))
expect("Bash cat .env still denied", code == 0 and denied(out), out)

code, out = run(tool("Bash", {"command": "echo ok"}))
expect("harmless Bash allowed", code == 0 and out.strip() == "", out)

if failures:
    print(f"test-security-hook: {len(failures)} failed")
    sys.exit(1)
print("test-security-hook: OK (Write, Edit, NotebookEdit, MultiEdit, Read, Grep, Bash)")
