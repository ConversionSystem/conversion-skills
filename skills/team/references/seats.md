# Seats and roles

The role model for a Team vault. A seat is a person plus a role plus a scope. Roles gate what a person can read, write, and approve. Permissions live in `_system/permissions.md`; this file defines what the roles mean.

## Roles

| role | reads | writes | approves |
|---|---|---|---|
| owner | everything | everything | pricing, offers, permissions, external sends |
| admin | everything except owner-only | most; not permissions or pricing | team content, SOPs |
| member | shared + own `Team/{person}/` | own workspace, shared drafts | nothing external |
| contractor | scoped folders only | scoped drafts only | nothing |
| viewer | shared read-only | nothing | nothing |

## Scope
- Each person has a `Team/{person}/` workspace (profile, tasks, notes).
- A seat's scope names the folders it may touch beyond the shared space.
- Contractors and viewers are least-privilege by default; widen only by explicit owner grant recorded in `_system/permissions.md`.

## Rules
- No role escalates itself. Permission changes are an owner-approved, logged action.
- Confidential facts (`confidential: true`) are visible only to seats whose scope includes them.
- A new seat starts at `member` or narrower, never `admin`, until the owner grants it.
