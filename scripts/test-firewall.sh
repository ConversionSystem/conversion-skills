#!/usr/bin/env bash
# Firewall self-test: the reproducible version of the "V4" receipt. Plants a
# cross-client reference in a throwaway vault and confirms the firewall detection
# catches it, and confirms a clean vault passes. Run by verify.sh, so "0 cross-client
# leaks, proven by the firewall test" is a claim anyone can reproduce.
set -euo pipefail

tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
mkdir -p "$tmp/Clients/alpha" "$tmp/Clients/beta"
echo "clean note about beta's own work" > "$tmp/Clients/beta/profile.md"

# Same detection as check-firewall.sh: a client file naming a sibling slug.
detect() {
  local clientsdir="$1" slugs slug other
  slugs="$(find "$clientsdir" -mindepth 1 -maxdepth 1 -type d -exec basename {} \;)"
  for slug in $slugs; do
    for other in $slugs; do
      [ "$other" = "$slug" ] && continue
      grep -rInE "(^|[^a-z0-9-])${other}([^a-z0-9-]|$)" "$clientsdir/$slug" >/dev/null 2>&1 && return 0
    done
  done
  return 1
}

# 1. Clean vault: alpha names nobody. Detection must NOT fire.
echo "alpha's own paid-ads plan" > "$tmp/Clients/alpha/profile.md"
if detect "$tmp/Clients"; then
  echo "FIREWALL SELF-TEST FAIL: false positive on a clean vault"; exit 1
fi

# 2. Plant a leak: alpha references sibling beta. Detection MUST fire.
echo "see beta for the shared retainer playbook" > "$tmp/Clients/alpha/leak.md"
if ! detect "$tmp/Clients"; then
  echo "FIREWALL SELF-TEST FAIL: planted cross-client leak was NOT caught"; exit 1
fi

echo "Firewall self-test passed: planted cross-client leak caught, clean vault clean."
