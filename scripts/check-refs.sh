#!/usr/bin/env bash
# Gate: every `/command` referenced in a skill body resolves to a real skill (or a
# known host command). Prevents dangling command references like the /seo-page and
# /decision the audit found.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"; cd "$ROOT"

ALLOW="command schedule plugin"   # generic placeholder + host commands, not skills
real=" $(ls skills | grep -v '^_lib$' | tr '\n' ' ') $ALLOW "
bad=0
while read -r cmd; do
  [ -z "$cmd" ] && continue
  case "$real" in
    *" $cmd "*) ;;
    *) echo "  phantom command reference: /$cmd"; bad=1;;
  esac
done < <(grep -rhoE '`/[a-z][a-z0-9-]+`' skills/*/SKILL.md | tr -d '`/' | sort -u)

# Bundled file references (references/ assets/ scripts/) must exist at the skill-relative
# path or at the repo root. Prevents the dangling references/ files the audit found.
for f in skills/*/SKILL.md; do
  slug=$(basename "$(dirname "$f")")
  while read -r ref; do
    [ -z "$ref" ] && continue
    [ -f "skills/$slug/$ref" ] || [ -f "$ref" ] || { echo "  missing bundled ref: $slug -> $ref"; bad=1; }
  done < <(grep -oE '(references|assets|scripts)/[A-Za-z0-9_.-]+\.(md|css|py|sh|json)' "$f" | sort -u)
done

if [ "$bad" = 1 ]; then echo "check-refs: FAIL"; exit 1; fi
echo "check-refs: OK (every /command and bundled reference in a skill body resolves)"
