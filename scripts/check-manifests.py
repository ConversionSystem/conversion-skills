#!/usr/bin/env python3
"""Manifest path check for the Cursor and Claude plugin files.

Every path value is relative, contains no '..' segment, and exists on disk.
JSON must parse. The logo file must exist. Name and version match across the
Cursor manifest and the Claude plugin manifest.
"""
import json
import os
import sys

FILES = [
    ".cursor-plugin/plugin.json",
    ".claude-plugin/plugin.json",
    ".claude-plugin/marketplace.json",
]
PATH_KEYS = {
    "skills",
    "agents",
    "rules",
    "commands",
    "hooks",
    "logo",
    "source",
    "mcpServers",
}
GENERIC = {"seo", "marketing"}


def load(path):
    try:
        with open(path, encoding="utf-8") as fh:
            return json.load(fh), None
    except Exception as exc:
        return None, str(exc)


def looks_like_path(key, value):
    if key in PATH_KEYS:
        return True
    if value.startswith(("./", "../", "/")):
        return True
    return False


def check_path(origin, value, problems):
    if "://" in value:
        problems.append(f"{origin}: URL is not a relative path: {value}")
        return
    if value.startswith("/") or (len(value) > 2 and value[1] == ":"):
        problems.append(f"{origin}: absolute path: {value}")
        return
    parts = value.replace("\\", "/").split("/")
    if ".." in parts:
        problems.append(f"{origin}: path contains '..': {value}")
        return
    rel = value[2:] if value.startswith("./") else value
    rel = rel.rstrip("/")
    target = rel if rel else "."
    if not os.path.exists(target):
        problems.append(f"{origin}: path does not exist: {value}")


def walk(node, trail, problems):
    if isinstance(node, dict):
        for key, value in node.items():
            walk(value, trail + [str(key)], problems)
    elif isinstance(node, list):
        for i, value in enumerate(node):
            walk(value, trail + [str(i)], problems)
    elif isinstance(node, str):
        key = trail[-1] if trail else ""
        if looks_like_path(key, node):
            check_path(".".join(trail), node, problems)


def main():
    problems = []
    docs = {}
    for path in FILES:
        data, err = load(path)
        if err:
            problems.append(f"{path}: invalid JSON: {err}")
            continue
        docs[path] = data
        walk(data, [path], problems)

    cursor = docs.get(".cursor-plugin/plugin.json") or {}
    claude = docs.get(".claude-plugin/plugin.json") or {}
    market = docs.get(".claude-plugin/marketplace.json") or {}
    if cursor.get("name") != "conversion-skills":
        problems.append(f"cursor name {cursor.get('name')!r} != 'conversion-skills'")
    if claude.get("name") != cursor.get("name"):
        problems.append(f"claude name {claude.get('name')!r} != cursor name {cursor.get('name')!r}")
    if cursor.get("version") != claude.get("version"):
        problems.append(
            f"version mismatch: cursor {cursor.get('version')!r} vs claude {claude.get('version')!r}"
        )
    plugins = market.get("plugins") or []
    if plugins and plugins[0].get("name") != cursor.get("name"):
        problems.append("marketplace plugin name does not match the Cursor manifest")
    if plugins and plugins[0].get("version") != cursor.get("version"):
        problems.append("marketplace plugin version does not match the Cursor manifest")
    logo = cursor.get("logo")
    if not logo:
        problems.append("cursor manifest missing logo")
    elif ".." not in logo.split("/") and not logo.startswith("/") and "://" not in logo:
        rel = logo[2:] if logo.startswith("./") else logo
        if not os.path.isfile(rel):
            problems.append(f"logo missing: {logo}")
    keywords = [str(k).lower() for k in cursor.get("keywords") or []]
    for word in GENERIC:
        if word in keywords:
            problems.append(f"keyword {word!r} is too generic for this manifest")
    for field in ("displayName", "description", "license", "homepage", "repository", "category"):
        if not cursor.get(field):
            problems.append(f"cursor manifest missing {field}")
    author = cursor.get("author") or {}
    if author.get("name") != "Conversion System" or author.get("email") != "steve@conversionsystem.com":
        problems.append(f"cursor author {author!r} does not match Conversion System")
    if cursor.get("skills") != "./skills/" or cursor.get("agents") != "./agents/":
        problems.append("cursor skills/agents paths must be ./skills/ and ./agents/")
    if "hooks" in cursor or "mcpServers" in cursor:
        problems.append("cursor manifest must not declare hooks or MCP servers")

    if problems:
        print("manifests: FAIL")
        for line in problems:
            print("  " + line)
        sys.exit(1)
    print(
        "manifests: OK "
        f"(name {cursor.get('name')}, version {cursor.get('version')}, logo {logo})"
    )


if __name__ == "__main__":
    main()
