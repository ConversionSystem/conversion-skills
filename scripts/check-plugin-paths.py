#!/usr/bin/env python3
"""Resolve plugin-root paths cited inside skills.

Looks for skills/_lib/*, agents/*, references/*, templates/*, and docs/* in
skill markdown. references/ may live beside the citing skill. Globs and
{a,b} lists must match at least one real file. agents/<name> may omit .md.
"""
import glob
import os
import re
import sys

# Optional <plugin>/ prefix. Brace groups keep their commas so {a,b} can expand.
# A bare skills/_lib/scan.py citation is written as <plugin>/skills/_lib/scan.py,
# and the slash before "skills" must not hide it.
TOKEN = re.compile(
    r"(?<![\w./-])(?:<plugin>/)?"
    r"((?:skills/_lib|agents|references|templates|docs)/"
    r"[A-Za-z0-9_.*\-]*"
    r"(?:\{[A-Za-z0-9_,.\- ]+\})?"
    r"[A-Za-z0-9_.*\-]*"
    r"(?:/(?:[A-Za-z0-9_.*\-]*(?:\{[A-Za-z0-9_,.\- ]+\})?[A-Za-z0-9_.*\-]*))*)"
)
# Concrete files under skills/ that are not the _lib shorthand above
# (for example <plugin>/skills/business-review/scripts/rollup.py).
PLUGIN_SKILL_FILE = re.compile(
    r"<plugin>/(skills/[A-Za-z0-9_\-]+(?:/[A-Za-z0-9_\-]+)*\.[A-Za-z0-9]+)"
)


def expand(token):
    token = token.rstrip(".")
    match = re.match(r"^(.*)\{([^{}]+)\}(.*)$", token)
    if not match:
        return [token]
    out = []
    for alt in match.group(2).split(","):
        out.extend(expand(match.group(1) + alt.strip() + match.group(3)))
    return out


def skill_dir_for(path):
    parts = path.split(os.sep)
    if len(parts) >= 2 and parts[0] == "skills" and parts[1] != "_lib":
        return os.path.join("skills", parts[1])
    return None


def exists(token, skill_dir):
    if "*" in token or "?" in token:
        matches = glob.glob(token)
        if skill_dir and token.startswith("references/"):
            matches += glob.glob(os.path.join(skill_dir, token))
        return bool(matches)
    options = [token]
    if token.startswith("agents/") and not os.path.splitext(token)[1]:
        options.append(token + ".md")
    if token.startswith("references/") and skill_dir:
        local = os.path.join(skill_dir, token)
        options = [local, token]
        if not os.path.splitext(token)[1]:
            options.append(local + ".md")
    return any(os.path.exists(opt) for opt in options)


def main():
    files = sorted(glob.glob("skills/**/*.md", recursive=True))
    missing = []
    seen = 0
    for path in files:
        skill_dir = skill_dir_for(path)
        text = open(path, encoding="utf-8").read()
        cited = []
        for match in TOKEN.finditer(text):
            cited.extend(expand(match.group(1)))
        for match in PLUGIN_SKILL_FILE.finditer(text):
            cited.append(match.group(1))
        # unique, stable
        for token in sorted(set(cited)):
            seen += 1
            if not exists(token, skill_dir):
                missing.append(f"{path}: {token}")
    print(f"plugin-paths: {seen} citations checked, {len(missing)} missing")
    if missing:
        print("plugin-paths: FAIL")
        for line in missing:
            print("  " + line)
        sys.exit(1)
    required = [
        "skills/_lib/scan.py",
        "agents/judge.md",
        "templates",
        "docs/orchestration.md",
        "docs/commands.md",
        "docs/confidentiality.md",
        "docs/connectors.md",
        "docs/portability.md",
    ]
    absent = [p for p in required if not os.path.exists(p)]
    if absent:
        print("plugin-paths: FAIL (required plugin files missing)")
        for line in absent:
            print("  " + line)
        sys.exit(1)
    print("plugin-paths: OK")


if __name__ == "__main__":
    main()
