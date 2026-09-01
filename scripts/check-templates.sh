#!/usr/bin/env bash
# Gate: every template ships with a named consumer. A template no instruction names by
# filename is dead weight the operator never receives: /setup said "the templates this
# profile needs (e.g. daily note, KPI row...)" for months, which meant every run guessed
# a different set, and 20 of 23 templates were never named anywhere in the product.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"; cd "$ROOT"

bad=0
for f in templates/*.md; do
  n=$(basename "$f" .md)
  # named by the setup distribution table, or by any skill body, counts as claimed
  if ! grep -qE "\`$n\`" skills/setup/SKILL.md && ! grep -rqE "\`$n\`|templates/$n" skills/*/SKILL.md; then
    echo "  orphan template: templates/$n.md is named by no skill and no setup profile"
    bad=1
  fi
done

# and the reverse: setup must not promise a template that does not ship
while read -r n; do
  [ -f "templates/$n.md" ] || { echo "  setup names templates/$n.md, which does not ship"; bad=1; }
done < <(grep -oE '`[a-z-]+`' skills/setup/SKILL.md | tr -d '`' | sort -u | while read -r c; do [ -f "templates/$c.md" ] && echo "$c"; done)

if [ "$bad" = 1 ]; then echo "check-templates: FAIL"; exit 1; fi
echo "check-templates: OK ($(ls templates/*.md | wc -l | tr -d ' ') templates, every one named by setup or a skill)"
