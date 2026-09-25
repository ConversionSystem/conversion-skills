# Getting Started

Conversion Skills is a set of 117 Claude skills. Run `/setup` and they build your business a vault: a folder of markdown files Claude treats as persistent memory, your context plus a memory ledger. The skills do real work and record what moved. No database. No platform. You own the files.

This guide takes you from nothing to a populated, governed vault. The machine work was timed at 1m39s on 2026-09-01 (`evals/runs/2026-09-01-setup-timed.md`); the rest is the time you take to answer the setup questions, which for most people puts the whole thing in the ten to twenty minute range.

## 1. What you need

| Need | Detail |
|------|--------|
| Claude | **Claude Code** (terminal, desktop app, or IDE) or Cowork. Not Claude Desktop, see the note under Install. |
| A folder | Empty. Best inside a synced drive (Google Drive, Dropbox, iCloud) so it backs up and syncs. |
| Git | Optional, recommended. Your history and your undo button. Install from git-scm.com. |
| A database | None. The files are the database. Git is the journal. |
| API keys or connectors | Optional. Only if you wire the daily operator or a delivery skill to a live tool. See `connectors.md`. The default needs none. |

You do not need to be technical. If you can use a chat box and a folder, you can run this.

## 2. Get access

Conversion Skills is free, and distributed by request rather than as a public download.

Email **steve@conversionsystem.com** with your business, your site, what you are trying to fix, and your GitHub handle. The handle is what gets added as a reader, so a request without one waits on a reply. You get reader access to the repository, usually the same day. That is the whole gate: no card, no call, no trial clock.

It is by request for one reason worth stating plainly. These skills write to your business's real files and read your real numbers. When one of them changes in a way that affects what it writes, we would rather tell the people running it than publish a diff and hope. Knowing who you are is what makes that possible.

Everything below assumes access is granted.

## 3. Install

**First, the one thing that trips people up.** "Claude Code" and "Claude Desktop" are different products with confusingly similar names, and each ships a desktop app for Mac and Windows.

- **Claude Code** is what this needs. It reads and writes files in a folder on your machine, and it is the only one with a `/plugin` command.
- **Claude Desktop** is the consumer chat app. It has no plugin mechanism and no folder to write your vault into.

If `/plugin` or `/setup` does nothing at all, this is almost always why: the app is running, it is just the wrong one. Download Claude Code from claude.com/claude-code before you start. If you are guiding someone else through the install, send them that link directly rather than telling them to search, because the search result they land on is usually the other product.

Two ways. Pick one.

### A. Zero infra (fastest)
1. Make an empty folder, ideally in a synced drive.
2. Open Claude in that folder (Claude Code: `cd` into it, or open the folder in the desktop app).
3. Run `/setup`. That is it. Setup installs the structure as it goes.

### B. As a Claude Code plugin
1. Add the marketplace:
   ```
   /plugin marketplace add ConversionSystem/conversion-skills
   ```
2. Install the plugin:
   ```
   /plugin install conversion-skills@conversion-skills
   ```
3. Open an empty folder and run `/setup`.

## 4. Pick a profile

`/setup` asks which one. One architecture, three shapes.

- **Solo.** One operator. Adds a sales pipeline.
- **Team.** People, roles, real permissions, an audit trail.
- **Agency.** Firewalled workspaces, one per client. No cross-client reads.

You can start Solo and grow into Team or Agency later. Nothing gets rebuilt. See `setup-guide.md`.

## 5. Your first run

1. Run `/setup`.
2. Pick your profile.
3. Paste your website URL. Drop a few docs if you have them (a deck, a pricing page, an about page). Setup reads them first, so it confirms what it can infer instead of asking you to type it.
4. Answer a few short questions. One-liner, what you sell, who you serve, your voice, your top goal for the next 90 days. Every question is skippable.
5. Setup builds the vault, seeds your first KPI baselines, and hands you a first deliverable plus a report card that shows what is solid, thin, or missing.

## 6. What you get

A folder like this:

```
CLAUDE.md     the map. Claude reads it first every session.
_system/      config, rules, permissions, audit log.
Company/      who you are: profile, brand, offers, ICP, strategy, stack.
Memory/       the KPI ledger (append-only), decisions, lessons, glossary.
Pipeline/     deals, accounts, prospects (Solo and Team).
Projects/     internal work.
Content/      your published marketing.
Operations/   SOPs, meetings, reviews, tasks.
Daily/        one note per day, plus weekly reviews.
Library/      reusable playbooks, templates, prompts, your brand voice.
Inbox/        drop anything here, triage daily.
```

Agency adds `Clients/{name}/` (firewalled). Team adds `Team/{person}/`.

The plugin install (B) also adds a reply check. When you work inside the vault, every run's final message is scanned before you see it. A message with an em-dash, a word from either blocklist, or a credential goes back to the run once to be fixed. Outside a vault it does nothing. The zero-infra install (A) has no hooks, so each skill's own final scan is the only check.

## 7. What to do next

- Tomorrow morning, run `/daily` for your brief and Top 3.
- Read `daily-use.md` for the operating rhythm.
- Read `commands.md` for the full list of what you can ask for.
- When you want the OS to update itself from meetings and email, read `connectors.md`.

## Running alongside the packs it grew from

Conversion Skills absorbed the working surface of several standalone skill packs (SEO, paid ads, marketing content, YouTube, design, sales, creative, meta utilities). If any of those packs is still installed next to this plugin, 60 of the 117 command names exist twice, and a bare `/seo-audit` is a coin flip.

Two clean ways to run:

1. **Disable the superseded packs** (recommended). Fully covered here, nothing lost by turning them off: `marketing`, `youtube`, `design`, `product`, `operations`, `sales`, `higgsfield`. Covered except a router or variant you likely never call: `seo` (keeps only its `seo` router and `seo-page`), `ads` (its `ads` router and `infographic-v2`), `creative` (older `infographic` variants). One pack keeps unique skills, so keep it if you use them: `meta` (`agent-browser`, `openrouter`, `refresh`).
2. **Invoke namespaced.** Every command here also answers to its full name, `conversion-skills:{command}` (for example `conversion-skills:seo-audit`). Unambiguous with any set of packs installed, at the cost of longer commands.

Either way, this plugin's skills state their boundaries in their own descriptions, so `/find-skill` can always tell you which one you want.

## Troubleshooting

- **"Nothing happened when I typed /setup."** First check you are in Claude Code and not Claude Desktop (see the note under Install; this is the most common cause and the two apps look alike). Then make sure Claude is pointed at the folder, and that the plugin is installed (path B) or that you are running in Claude Code (path A).
- **"It is asking me a lot of questions."** Skip the ones you do not know. The report card tells you what to fill in later. You do not need a complete answer to start.
- **"I want to undo something."** If you used git, every session is a commit. Roll back to any point. This is why git is recommended.
- **"Where do my files live?"** In your folder. Open it in Finder or Explorer any time. They are plain markdown.

By Angel Castro · AI & Automation Lead · linkedin.com/in/angelecastro
