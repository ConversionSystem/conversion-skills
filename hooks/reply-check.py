#!/usr/bin/env python3
"""The reply check: the final message of a run inside a Conversion Skills vault is scanned before the owner
sees it, and sent back once if it breaks a rule the scanner can see.

Runs as a Claude Code Stop hook. It reads the hook's JSON on standard input and:

- does nothing outside a vault (no `_system/config.md` and root `CLAUDE.md` at or above the session's cwd),
  so every other project is untouched;
- does nothing when the reply was already sent back once (`stop_hook_active`), so a reply is returned at
  most one time;
- otherwise scans the final message with skills/_lib/scan.py for FIX lines only (em-dashes, the house
  blocklist, the vault's avoid list, credential values). If any is found it exits 2 and lists them on
  standard error, which Claude Code hands back to the run to correct before the message reaches the owner.

Why: across eight measured batches, runs told to scan their own reply did not. With the in-run scanner, runs
scanned a draft and then sent a different message. Only a check on the message as sent closes that.
"""
import json, sys
from pathlib import Path

PLUGIN = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PLUGIN / "skills" / "_lib"))

def vault_root(start):
    p = Path(start or ".").resolve()
    for d in [p, *p.parents][:8]:
        if (d / "_system" / "config.md").is_file() and (d / "CLAUDE.md").is_file():
            return d
    return None

def last_message(event):
    text = event.get("last_assistant_message")
    if isinstance(text, str) and text.strip():
        return text
    path = event.get("transcript_path")
    if not path:
        return ""
    last = ""
    try:
        for line in open(path, encoding="utf-8"):
            try:
                d = json.loads(line)
            except ValueError:
                continue
            m = d.get("message", {})
            if m.get("role") == "assistant" and isinstance(m.get("content"), list):
                t = "".join(b.get("text", "") for b in m["content"] if b.get("type") == "text")
                if t.strip():
                    last = t
    except OSError:
        return ""
    return last

def main():
    try:
        event = json.load(sys.stdin)
    except ValueError:
        return 0
    if event.get("stop_hook_active"):
        return 0
    root = vault_root(event.get("cwd"))
    if root is None:
        return 0
    text = last_message(event)
    if not text:
        return 0
    try:
        import scan
    except ImportError:
        return 0
    avoid, _ = scan.vault_avoid(root, None)
    cfg = {"house": scan.house_blocklist(PLUGIN / "BRAND.md"), "avoid": avoid, "bang": False, "from": [], "others": []}
    hits = [h for h in scan.scan_text("reply", text, cfg, is_reply=True) if h[0] == "FIX"]
    if not hits:
        return 0
    lines = [f"  line {n}: {what}: {found}" for _, _, n, what, found in hits]
    sys.stderr.write(
        "Conversion Skills reply check: before this reply reaches the owner, fix these lines in it, then send the "
        "corrected reply in full. Replace each em-dash with a comma, period or parentheses; cut or reword each listed "
        "word; never repeat a credential value. This check sends a reply back once.\n" + "\n".join(lines) + "\n")
    return 2

if __name__ == "__main__":
    sys.exit(main())
