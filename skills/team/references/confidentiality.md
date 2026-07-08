# Team confidentiality

How a Team vault keeps sensitive facts scoped. For the full ownership, firewall, and secrets model see `docs/confidentiality.md`; this file is the team-scope summary the skill applies.

## The confidential flag
- Any file may carry `confidential: true` in frontmatter.
- Confidential facts are visible only to seats whose scope includes them (see `references/seats.md`).
- Never copy a confidential fact into a shared or lower-scope file to "add context".

## Secrets
- Credentials never live in the vault. Connectors reference a `secret-ref`, never the secret itself.
- `scripts/scan-secrets.sh` fails the build if a credential-shaped string appears on the shipped surface.
- If a secret is pasted by accident, remove it, rotate it, and note the incident.

## Scoping rules
- Company-sensitive facts (pricing internals, comp, unreleased plans) are owner or admin scope by default.
- A person sees the shared space plus their own `Team/{person}/` plus explicitly granted folders, nothing more.
- Ambiguous ownership routes to `Inbox/` for a human to place, never a guess into a shared file.

## Audit
- Permission changes and external sends are logged under `_system/audit/`.
- The trail is append-only; it records who was granted what and when.
