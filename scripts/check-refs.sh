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

if [ "$bad" = 1 ]; then echo "check-refs: FAIL"; exit 1; fi
echo "check-refs: OK (every /command in a skill body resolves to a real skill)"
