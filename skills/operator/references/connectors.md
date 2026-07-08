# Operator connector pull recipes

Per-connector recipes for the daily operator run. Only pull from a connector whose `status` is `active` in `_system/connectors.md`, and stay inside the category budget cap in `_system/config.md`. Every pulled fact is routed to its canonical home and logged.

Confidence on any KPI row derived from a pull: `reported` for platform-stated numbers, `inferred` for anything computed or estimated, never `confirmed` unless the source is authoritative and exact.

## Category to recipe

| category | what to pull | canonical home | budget note |
|---|---|---|---|
| meetings / transcripts | new meeting notes and transcripts since last run | `Operations/meetings/{slug}-{date}.md` | cap on number of transcripts per run |
| chat (Slack, etc.) | unread mentions and threads in scoped channels | decisions to `Memory/decisions/`, tasks to `Operations/tasks.md`, else `Inbox/` | cap on channels and message count |
| email | unread in scoped labels, action-needed only | tasks to `Operations/tasks.md`, facts to their home, else `Inbox/` | cap on messages scanned |
| calendar | today and next 7 days | `Daily/YYYY-MM-DD.md` day note | usually cheap, one call |
| CRM | deal-stage changes, new prospects, closed deals | `Pipeline/` (Solo/Team only); metric movements to the ledger | cap on records synced |
| PM (project tools) | status changes, new tasks assigned | `Operations/tasks.md` or `Team/{person}/tasks.md` | cap on items |

## Auth
Read credentials only by the connector's `secret-ref` in `_system/connectors.md`, never the secret itself, and never write a secret into the vault. If a connector needs auth it does not have, mark it a data-gap for the run and continue.

## Stop conditions
- A category cap is a hard stop for that category; note the remainder and move on.
- A connector that errors or lacks auth becomes a one-line data-gap in the run report, never a guess.
- Nothing is sent or published. The operator drafts and files; a human acts.
