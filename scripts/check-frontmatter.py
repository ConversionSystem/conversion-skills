#!/usr/bin/env python3
"""Cursor skill frontmatter check.

Exactly 117 skills. Every SKILL.md has YAML frontmatter whose name equals the
folder name and whose description is a non-empty string. Descriptions longer
than 1024 characters are listed and left unchanged.
"""
import glob
import os
import sys

import yaml

EXPECTED = 117
LIMIT = 1024
files = sorted(glob.glob("skills/*/SKILL.md"))
bad = []
long = []
for f in files:
    folder = os.path.basename(os.path.dirname(f))
    if folder == "_lib":
        bad.append(f"{f}: _lib must not carry a SKILL.md")
        continue
    text = open(f, encoding="utf-8").read()
    parts = text.split("---", 2)
    if len(parts) < 3 or parts[0].strip():
        bad.append(f"{f}: missing YAML frontmatter")
        continue
    try:
        meta = yaml.safe_load(parts[1]) or {}
    except Exception as exc:
        bad.append(f"{f}: YAML error: {exc}")
        continue
    name = meta.get("name")
    desc = meta.get("description")
    if name != folder:
        bad.append(f"{f}: name {name!r} != folder {folder!r}")
    if not isinstance(desc, str) or not desc.strip():
        bad.append(f"{f}: description is missing or empty")
    elif len(desc) > LIMIT:
        long.append((folder, len(desc)))

agents = sorted(glob.glob("agents/*.md"))
for f in agents:
    text = open(f, encoding="utf-8").read()
    parts = text.split("---", 2)
    if len(parts) < 3 or parts[0].strip():
        bad.append(f"{f}: agent missing YAML frontmatter")
        continue
    try:
        meta = yaml.safe_load(parts[1]) or {}
    except Exception as exc:
        bad.append(f"{f}: agent YAML error: {exc}")
        continue
    if not isinstance(meta.get("name"), str) or not meta["name"].strip():
        bad.append(f"{f}: agent missing name")
    if not isinstance(meta.get("description"), str) or not str(meta.get("description")).strip():
        bad.append(f"{f}: agent missing description")

if len(files) != EXPECTED:
    bad.append(f"skill count {len(files)} != {EXPECTED}")

print(f"frontmatter: {len(files)} skills, {len(agents)} agents, {len(long)} descriptions over {LIMIT} chars")
if long:
    print("descriptions over 1024 chars (listed, not rewritten):")
    for folder, n in long:
        print(f"  {folder}: {n} chars")
else:
    print("descriptions over 1024 chars: none")
if bad:
    print("frontmatter: FAIL")
    for line in bad:
        print("  " + line)
    sys.exit(1)
print("frontmatter: OK")
