#!/usr/bin/python3 -I
"""Claude Code Stop hook: scan the reply that is actually sent.

A skill tells the model to scan its draft, then the model often rewrites the
reply after that scan. This hook runs when the turn ends, so it sees the last
assistant text, the one the owner reads.

It blocks the stop only on FIX lines from skills/_lib/scan.py (em-dash, house
blocklist, vault avoid list, a from-price with the word missing, a credential).
REVIEW lines do not block. Another client's name is not checked on a reply.

Fail open when there is nothing safe to scan: no vault, no transcript, a
transcript that does not parse, or the scanner is missing. A missing scanner
means this hook was copied without the plugin. Blocking every session then
would brick the editor.

A reply the model will not clean must not loop forever. The hook blocks at
most twice per session, then allows the stop.

On a vault with more than one client directory the hook does not guess which
client is active, so client offers and that client's avoid list are not
applied. The house blocklist still is.
"""
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

MAX_BLOCKS = 2
PLUGIN = Path(__file__).resolve().parents[2]
SCAN = PLUGIN / "skills" / "_lib" / "scan.py"
SKIP_CLIENTS = {"_archive", "_system"}


def counter_path(session_id):
    safe = re.sub(r"[^A-Za-z0-9._-]", "", session_id or "nosession")[:80] or "nosession"
    return Path(tempfile.gettempdir()) / ("cs-reply-scan-" + safe + ".count")


def read_count(path):
    try:
        return int(path.read_text(encoding="utf-8").strip() or "0")
    except (OSError, ValueError):
        return 0


def write_count(path, n):
    try:
        path.write_text(str(n), encoding="utf-8")
    except OSError:
        pass


def find_vault(cwd):
    try:
        start = Path(cwd).resolve()
    except OSError:
        return None
    for parent in [start, *start.parents]:
        if (parent / "Company" / "brand.md").is_file():
            return parent
        if (parent / "Memory" / "kpi-ledger.md").is_file():
            return parent
        clients = parent / "Clients"
        if clients.is_dir() and any(p.is_dir() and p.name not in SKIP_CLIENTS for p in clients.iterdir()):
            return parent
    return None


def sole_client(vault):
    root = vault / "Clients"
    if not root.is_dir():
        return None
    slugs = [p.name for p in root.iterdir() if p.is_dir() and p.name not in SKIP_CLIENTS and not p.name.startswith(".")]
    return slugs[0] if len(slugs) == 1 else None


def assistant_text(obj):
    if not isinstance(obj, dict):
        return None
    msg = obj.get("message") if isinstance(obj.get("message"), dict) else None
    role = (msg or {}).get("role") or obj.get("role")
    kind = obj.get("type")
    if role != "assistant" and kind != "assistant":
        return None
    content = (msg or obj).get("content")
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for block in content:
            if isinstance(block, str):
                parts.append(block)
            elif isinstance(block, dict) and isinstance(block.get("text"), str) and block.get("type", "text") == "text":
                parts.append(block["text"])
        return "\n".join(parts)
    return ""


def last_assistant_text(path):
    """The last assistant text in a JSONL transcript, or None if it cannot be read."""
    try:
        size = path.stat().st_size
        with path.open(encoding="utf-8", errors="replace") as fh:
            if size > 1_000_000:
                fh.seek(max(0, size - 1_000_000))
                fh.readline()
            raw_lines = fh.readlines()
    except OSError:
        return None
    parsed = False
    text = None
    for line in raw_lines:
        line = line.strip()
        if not line:
            continue
        try:
            obj = json.loads(line)
        except json.JSONDecodeError:
            continue
        parsed = True
        got = assistant_text(obj)
        if got is not None:
            text = got
    if parsed:
        return text
    blob = "".join(raw_lines).strip()
    if blob.startswith("["):
        try:
            arr = json.loads(blob)
        except json.JSONDecodeError:
            return None
        if isinstance(arr, list):
            for obj in arr:
                got = assistant_text(obj)
                if got is not None:
                    text = got
            return text
    return None


def block(reason):
    print(json.dumps({"decision": "block", "reason": reason}))


def scan_reply(vault, client, text):
    if not SCAN.is_file():
        return None
    cmd = [sys.executable, "-I", str(SCAN), "--vault", str(vault), "--reply", "-"]
    if client:
        cmd[5:5] = ["--client", client]
    try:
        proc = subprocess.run(cmd, input=text, capture_output=True, text=True, timeout=15)
    except (OSError, subprocess.TimeoutExpired):
        return None
    return proc.stdout, proc.returncode


def main():
    raw = sys.stdin.read()
    try:
        data = json.loads(raw) if raw.strip() else {}
    except json.JSONDecodeError:
        return 0
    if not isinstance(data, dict):
        return 0
    session = str(data.get("session_id") or "nosession")
    count_file = counter_path(session)
    if read_count(count_file) >= MAX_BLOCKS:
        return 0
    transcript = data.get("transcript_path")
    if not isinstance(transcript, str) or not transcript:
        return 0
    text = last_assistant_text(Path(transcript))
    if not text or not text.strip():
        return 0
    vault = find_vault(data.get("cwd") or ".")
    if vault is None:
        return 0
    scanned = scan_reply(vault, sole_client(vault), text)
    if scanned is None:
        return 0
    stdout, code = scanned
    fix_lines = [ln[:200] for ln in stdout.splitlines() if ln.startswith("FIX")]
    if code != 1 and not fix_lines:
        write_count(count_file, 0)
        return 0
    write_count(count_file, read_count(count_file) + 1)
    review = [ln[:200] for ln in stdout.splitlines() if ln.startswith("REVIEW")][:4]
    shown = "\n".join(fix_lines[:12] + review)
    block(
        "The reply that would be sent still has rule breaks. Fix every FIX line, "
        "then send that corrected text. Do not claim the scan was clean until it is.\n" + shown
    )
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except SystemExit:
        raise
    except Exception:
        # A crash must not trap the session. The security hook fails closed; this one does not.
        sys.exit(0)
