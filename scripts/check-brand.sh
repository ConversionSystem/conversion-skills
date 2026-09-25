#!/usr/bin/env bash
# Conversion System brand gate. Fails on any em-dash or any blocklist word on the
# shipped surface. Implements the guidelines badge: 0 em-dashes, 0 partnerships.
# BRAND.md is scanned for em-dashes but exempt from the blocklist scan (it names the list).
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"; cd "$ROOT"
SURFACE=(skills templates docs agents site hooks README.md SKILLS.md BRAND.md GLOSSARY.md examples .claude-plugin assets NOTICE llms.txt)
fail=0

# (a) em-dash (U+2014). En-dash (U+2013) in ranges is allowed and not matched here.
if grep -rIl '—' "${SURFACE[@]}" >/dev/null 2>&1; then
  echo "BRAND FAIL: em-dash found (brand mandates 0):"
  grep -rIno '—' "${SURFACE[@]}" 2>/dev/null | head -50 | sed 's/^/    /'
  fail=$((fail+1))
fi

# (b) blocklist words and phrases (skip BRAND.md, which documents the list)
WORDS='partner|journey|unlock|empower|transformative|holistic|seamless|synergize|ecosystem|scalable|reimagined|elevate|solutions'
PHRASES=("best-in-class" "world-class" "cutting-edge" "let's chat" "we'd love to" "circle back" "touch base" "north star" "hop on a quick call" "thought leadership" "drive value" "10x your")
while IFS= read -r f; do
  [ "$(basename "$f")" = "BRAND.md" ] && continue
  if grep -IinwE "$WORDS" "$f" >/dev/null 2>&1; then
    echo "BRAND FAIL: blocklist word in $f"; grep -IinwE "$WORDS" "$f" | sed 's/^/    /'; fail=$((fail+1))
  fi
  for p in "${PHRASES[@]}"; do
    if grep -Iin -F -i -- "$p" "$f" >/dev/null 2>&1; then
      echo "BRAND FAIL: blocklist phrase '$p' in $f"; fail=$((fail+1))
    fi
  done
done < <(grep -rIl . "${SURFACE[@]}" 2>/dev/null || true)

# (c) the byline URL on every surface matches the one BRAND.md defines. A byline is a
# brand element, and a stale one is a dead link on a published page: the shipped byline
# pointed at a profile that was not the owner's, in 19 places, until it was caught by hand.
CANON=$(grep -m1 -o 'linkedin\.com/in/[A-Za-z0-9-]*' BRAND.md || true)
if [ -n "$CANON" ]; then
  while IFS= read -r f; do
    [ "$f" = "audit/FINDINGS.md" ] && continue   # historical evidence, quoted as it was
    while IFS= read -r found; do
      if [ "$found" != "$CANON" ]; then
        echo "BRAND FAIL: byline URL in $f is $found, BRAND.md defines $CANON"
        fail=$((fail+1))
      fi
    done < <(grep -o 'linkedin\.com/in/[A-Za-z0-9-]*' "$f" 2>/dev/null || true)
  done < <(grep -rIl 'linkedin\.com/in/' "${SURFACE[@]}" audit 2>/dev/null || true)
fi

# (d) retired claims. Each was on a public surface once, was found to be unmeasured or
# overruled, and was removed. A removal with no check comes back: the ten-minute setup
# claim was taken off the site and README on 2026-09-01 and survived on seven lines in
# five files for three weeks. A line that names a claim in order to forbid it ("Do not
# restore ...") is documentation, not the claim, and is exempt.
PRICING=(docs/pricing.md docs/sales-page.md docs/demo.md docs/README.md docs/getting-started.md site/index.html README.md llms.txt)
retired() {  # retired <label> <regex> <files...>
  local label="$1" rx="$2"; shift 2
  local hits
  hits=$(grep -rIniE "$rx" "$@" 2>/dev/null | grep -v -i "do not restore" || true)
  if [ -n "$hits" ]; then
    echo "BRAND FAIL: retired claim ($label):"; echo "$hits" | head -10 | sed 's/^/    /'; fail=$((fail+1))
  fi
}
retired "unmeasured setup time; the timed run measured 1m39s of machine work plus answers" \
  '10-minute|\b10 min\b|\b10 minutes|ten-minute|ten minutes' "${SURFACE[@]}"
retired "a test proves the scanner, not the absence of leaks" \
  '\b0 cross-client leaks|leaks? (proven|guaranteed)' "${SURFACE[@]}"
retired "no refund guarantee, by owner decision 2026-09-02" \
  'refund' "${PRICING[@]}"
retired "no published figures, by owner decision 2026-09-02; pricing is quoted in writing" \
  '\$[0-9]' "${PRICING[@]}"
retired "Conversion OS is no longer a product on any surface" \
  'Conversion OS' "${SURFACE[@]}"

if [ "$fail" -gt 0 ]; then echo "Brand check FAILED."; exit 1; fi
echo "Brand check passed: 0 em-dashes, 0 blocklist terms on the surface."
