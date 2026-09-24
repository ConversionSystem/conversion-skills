#!/usr/bin/env bash
# Gate: agency-scoped vault paths follow the client canon. Client deliverables live
# under Clients/{slug}/work/, the per-client ledger is Clients/{slug}/goals.md, and
# client context is read from Clients/{slug}/context/. Prevents the agency-path drift
# (Projects/ Content/ final/ Memory/ and bare icp/brand reads) the audit found.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"; cd "$ROOT"
bad=0

if grep -rnE 'Clients/\{slug\}/(Projects|Content|final)/' skills/; then
  echo "  ^ client deliverables go under Clients/{slug}/work/"; bad=1
fi
if grep -rnE 'Clients/\{slug\}/Memory/' skills/; then
  echo "  ^ the per-client ledger is Clients/{slug}/goals.md, not a per-client Memory/"; bad=1
fi
if grep -rnE 'Clients/\{slug\}/(icp|brand|brand-voice)\.md' skills/; then
  echo "  ^ read client context from Clients/{slug}/context/{icp,brand,offers}.md"; bad=1
fi
if grep -rnE 'Clients/\{slug\}/Library/' skills/; then
  echo "  ^ client voice is Clients/{slug}/context/brand.md, not a per-client Library/"; bad=1
fi

# The company context files /setup scaffolds are single files. Five skills read Company/offers/
# and two more wrote to Company/brand/ or Company/stack/, folders no vault has (found 2026-09-25
# staging the Design batch: /stitch read its offer from a path that never exists).
if grep -rnE 'Company/(offers|icp|stack|brand|profile|strategy|constraints)/' skills/; then
  echo "  ^ these are single files /setup scaffolds: Company/{offers,icp,stack,brand,profile,strategy,constraints}.md"; bad=1
fi

if [ "$bad" = 1 ]; then echo "check-paths: FAIL"; exit 1; fi
echo "check-paths: OK (deliverables under work/, ledger goals.md, context under context/, company files are files)"
