# Conversion Skills

**CONVERSION / SKILLS** · by Conversion System. A Cursor and Claude Code plugin: 117 skills that keep a business's context in a folder you own and do the work from that folder. Markdown and git. No database.

This tree is the plugin package, on the `plugin-packaging` branch. It is not listed on a marketplace. The repository stays private until Steve approves an open-source license. Do not merge this branch into `main`.

## Install

### Grok Bot and Cursor, once listed

When Conversion Skills is listed, install it from the host's plugin directory. Nothing has been submitted. Until a listing exists, load it locally:

1. Copy this branch's tree to `~/.cursor/plugins/local/conversion-skills` (a real directory, not a symlink that points outside that folder).
2. Reload the window.
3. Confirm the plugin under Customize. It ships 117 skills and 9 agents.

It does not ship hooks. It does not ship MCP servers. It does not ask for a credential.

### Claude Code

The library on `main` is already a Claude Code plugin. For a reader of this private repository:

```
/plugin marketplace add ConversionSystem/conversion-skills
/plugin install conversion-skills@conversion-skills
```

That install follows `main`, not this branch. Open an empty folder and run `/setup`.

## The vault

The vault is a folder of markdown on your machine. `/setup` creates it: `Company/`, `Memory/`, and, for an agency, `Clients/{slug}/`. Skills read that context and write to `Projects/` or `Content/`. You keep the files.

No network endpoints and no credentials by default. A connector is optional, off until you register one, and the only shipped connector is a calendar file (`skills/_lib/ics_calendar.py`). Chat, email, and CRM stay registry entries with no client in this package.

## The 8 modules

7 core module skills, one each. 110 workflow library skills beside them.

1. **Setup.** Empty folder to a governed vault.
2. **Memory.** Persistent business memory and the append-only KPI ledger.
3. **Operator.** A daily run that reads the vault and drafts the day. Drafts only.
4. **Optimizer.** Audits the vault and ships a fix per finding.
5. **Team OS.** Shared knowledge, role scoping, permissions.
6. **Client OS.** Firewalled per-client delivery. One client per task.
7. **Connector layer.** Optional. Off unless you register a connector.
8. **Workflow Library.** 110 delivery skills.

23 document templates ship under `templates/`, including `templates/routers/`. Three example vaults ship under `examples/`.

## Logo

`assets/logo.svg` is a type wordmark, `CONVERSION / SKILLS`, Ink `#0a0a0a` with one Orange `#ff5a1f` slash, taken from `BRAND.md` and `assets/brand-tokens.css`. The library had no logo file. Review it before any listing.

## Gates

`scripts/verify-plugin.sh` runs the secret scan, the firewall self-test, and the library gates that still apply on this tree. `scripts/verify.sh` is unchanged. Its scorecard and eval steps read `evals/`, which this package does not ship.

## License

See `LICENSE`. The first line is the pending decision. The proprietary terms under it are the current terms. An open-source license is required before this repository goes public.
