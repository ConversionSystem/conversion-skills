# Sync options

How a Team vault stays shared across people. Pick one; all keep the vault as plain files the team owns.

## Git (default)
- The vault is a git repo; each person clones it and pulls/pushes.
- Pros: full history, offline work, review via branches or PRs, no third party.
- Cons: needs basic git literacy; merge conflicts on the same file.
- Best for: technical teams, and anyone who wants the journal git provides.

## Shared folder (Dropbox, Drive, iCloud)
- The vault lives in a synced folder every person mounts.
- Pros: zero git; instant for non-technical members.
- Cons: no real history, last-write-wins conflicts, weaker audit trail.
- Best for: small non-technical teams who value simplicity over history.

## Hybrid
- One person owns the git repo; others work in a synced mirror that the owner commits from.
- Pros: history without asking everyone to learn git.
- Cons: the owner is a bottleneck for commits.

## Conflict rules (any option)
- One concept per file keeps conflicts rare; the taxonomy is the real conflict avoidance.
- The KPI ledger is append-only; never rewrite a row to resolve a conflict, add a new row.
- On a genuine conflict, route the losing version to `Inbox/` with a note rather than overwriting.
