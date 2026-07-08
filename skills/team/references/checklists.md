# Team checklists

Repeatable checklists for running a Team vault. Each is a discipline, not a suggestion.

## Onboard a person
- [ ] Create `Team/{person}/` (profile, tasks, notes).
- [ ] Assign a role and scope; record it in `_system/permissions.md` (owner-approved).
- [ ] Grant only the connectors and folders the role needs.
- [ ] Point them at the root router `CLAUDE.md` and the shared conventions.
- [ ] Seed their first week's tasks from `Operations/tasks.md`.

## Offboard a person
- [ ] Revoke connector access and any `secret-ref` they held.
- [ ] Reassign open tasks and owned files.
- [ ] Archive `Team/{person}/` (do not delete; keep the record).
- [ ] Remove their seat from `_system/permissions.md` with a dated note.

## Weekly team hygiene
- [ ] Every open task has an owner and a next step.
- [ ] Decisions from the week are in `Memory/decisions/` with source and confidence.
- [ ] Metrics that moved are appended to the ledger, none backfilled.
- [ ] Stale `Inbox/` items are routed to their canonical home.

## Before granting elevated access
- [ ] The request names the exact folders or connectors and why.
- [ ] The owner approves explicitly; the grant is logged in `_system/permissions.md`.
- [ ] The grant is the minimum scope that does the job, never blanket admin.
