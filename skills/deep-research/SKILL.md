---
name: deep-research
description: Run a multi-source research task, fan out, read sources, verify key claims, and write a cited report with per-claim confidence, for "deep research", "research this", "cited research report", or "find sources on". Run /deep-research.
---

# Deep Research

Fan out across many sources, read them, verify the load-bearing claims, and write a cited report where every claim carries a confidence note. Cite everything, invent nothing.

## When to use
- You need a fact-checked, multi-source brief before a decision, a pitch, or a piece of content.
- A claim, number, or vendor assertion needs verification against independent sources.
- You are mapping a market, a competitor, or a topic and want sourced evidence, not vibes.
- Do not use for single-source lookups or for anything where you already hold the answer in the vault. Check Memory/ and Company/ first.
- NOT for verifying the claims in one existing document (use `/fact-checker`); this fans out to build a new multi-source brief.

## Inputs
- The research question, refined to one sentence. If it is underspecified (no scope, no region, no timeframe), ask 2 or 3 narrowing questions first, then proceed with the tightened version.
- Optional: a deadline date, a depth target (number of sources), and any must-include or must-exclude sources.
- Optional connectors from `_system/connectors.md` if web fetch or search is wired up. None are required; you can run with manual source paste.

## Process
1. Read `_system/rules` and `Library/styles/brand-voice.md` so the report obeys voice and guardrails.
2. Scope. Restate the question in one sentence, then decompose it into 5 search angles that cover the question from different directions (definition, current state, counter-evidence, numbers, primary sources). Write the angles to `Projects/{slug}/brief.md`.
3. Search. Run one search pass per angle, 5 in total. Collect every result URL with its title and a one-line reason it matters. Save the raw list to `Projects/{slug}/data/search-results.md`. A search result is a lead, never a source: no number, quote, or claim from a result snippet or a search engine's summary may be cited, to any URL, until the page itself has been fetched and the claim located on it. This is the failure the eval judge measured: a market figure written from a search summary and attributed to a page that says a different number.
4. Fetch. Deduplicate URLs, drop low-trust and duplicate domains, then fetch the top 15 sources. For each, extract the falsifiable claims (a claim you could prove wrong with evidence). Save extracted claims with their source URL and access date to `Projects/{slug}/data/claims.md`, and record the fetch outcome per URL. A URL that would not fetch (403, timeout, paywall, dead link) is not a source: it supports nothing, no matter how plausible the snippet looked. Either find the same fact on a page that does fetch, or carry the claim as unverified with the fetch failure named. The claims file is the only place report claims may come from; if a claim is not in it with a fetched source, it does not exist.
5. Verify. For each key claim, run a 3-vote adversarial check: try three times to refute it from independent sources. A claim is killed only when 2 of 3 votes refute it. Record the votes and the surviving verdict in `Projects/{slug}/data/verification.md`.
6. Synthesize. Merge claims that say the same thing, rank by confidence, and write the report to `Projects/{slug}/final/report.md`. Every claim gets an inline source citation and a confidence tag from exactly three values, high, medium, or low, with one line on why; no hybrids like medium-low, no untagged claims, and load-bearing claims carry their own access date rather than leaning on a blanket one. Open with a 5-line summary, close with open questions and gaps.
7. If a finding changes a tracked number or a standing decision, append it: a row to `Memory/kpi-ledger.md` for a metric, or a note under `Memory/decisions/` for a decision. Never edit prior ledger rows.
8. Close the signals loop before you hand anything back. If a required input was missing or stale, or two sources contradicted each other, append one row to `Memory/signals.md` (Agency: the active client's `Clients/{slug}/signals.md`) naming the input, what was wrong with it, and the source you proceeded on. Then say so in the output. Narrating the gap without appending the row is the failure this step exists to prevent: append first, then describe. If every input was present and fresh, append no row and say that instead. A signal is only for an input this skill's own Inputs or steps require that is missing or stale, or for two sources that disagree on the same fact, which includes two of the client's own context files disagreeing with each other. A rule break this skill resolves in its own steps is a finding for the output, not a signal, and something the contract never asks for is not a gap. Check the premise against the files before you append: the queue is append-only, so a false row can never be withdrawn.
9. Before you hand anything back, scan every file you wrote and the reply itself for em-dashes, for each word on the house blocklist in `BRAND.md`, and for each word the vault's own `Company/brand.md` (Agency: the client's `context/brand.md`) tells you to avoid, and fix every hit. The house list and the vault's list are different lists; check both. A rule you were given and never checked your output against is a rule you did not apply: four of five judged runs wrote em-dashes, and the one that wrote none was the one whose contract told it to check. Your reply is written after your files, so it is where a miss survives: scan its final text the same way before you send it, headings and file lists included, and never tell the owner a scan came back clean unless it ran on that text. `BRAND.md` is read here for its blocklist only: its palette, typefaces and components are Conversion System's own and, as it says, not shared, so never apply them to the vault's work, or name them in its files, unless the vault's own `Company/brand.md` sets them. Check against the lists; never copy them into a file you write or into the reply, where every word becomes a hit. On an Agency run, check too that no file written for the active client names, quotes or describes another client, not even to record that a request about one was declined: that reason goes to the owner in the reply, where it stays inside the agency. Run the bundled scanner to do this, so the check happens instead of being remembered: write your reply in full first, then pipe that exact text to `python3 <plugin>/skills/_lib/scan.py --vault <vault root> --reply - <every file you wrote>` (Agency: add `--client <slug>`). Fix every FIX line and run it again; for each REVIEW line, cite the source in the vault or cut the claim. If Python or the script is missing, make the same checks by hand and say so. Send the reply exactly as it was scanned; if you change a word after the scan, scan again. Tell the owner the scan came back clean only if its last run printed `0 to fix` on the text you send.

## Outputs
- `Projects/{slug}/brief.md` · the question, the 5 angles, and scope.
- `Projects/{slug}/data/search-results.md` · raw result list with reasons.
- `Projects/{slug}/data/claims.md` · extracted claims with source and access date.
- `Projects/{slug}/data/verification.md` · 3-vote results per key claim.
- `Projects/{slug}/final/report.md` · the cited report, claims ranked by confidence, each tagged high, medium, or low.
- Optional: one appended row in `Memory/kpi-ledger.md` (columns: date, metric, baseline, current, target, source, confidence, note) and/or a note in `Memory/decisions/` when a finding moves a number or a decision.
- A row appended to `Memory/signals.md` (Agency: the active client's `Clients/{slug}/signals.md`) for each missing, stale, or contradictory input, or an explicit statement that every input was present and fresh.

## Guardrails
- FETCHED OR IT IS NOT A SOURCE: no claim ships attributed to a URL this run did not itself fetch and read. Search snippets, engine summaries, and model memory are leads, not sources; attributing a number to a page that does not contain it is worse than no citation, because it launders a guess into evidence.
- PROVENANCE: cite every claim with its source URL and access date. Never invent a metric, a quote, or a statistic. If a claim cannot be sourced, mark it unverified and say so.
- SIGNAL, DO NOT PATCH · when a required input is missing or stale, or two sources contradict, append one row to the signals queue (`Memory/signals.md`, or the active client's `Clients/{slug}/signals.md` on Agency work), proceed on the freshest source, and say so in the output. Never silently work around bad context.
- Confidence is mandatory. Every claim in the report carries high, medium, or low with a one-line reason. Low-confidence claims are flagged, not hidden.
- Independence: the 3 verification votes must draw on independent sources. Three citations of the same press release count as one.
- DRAFT-ONLY: the report is a research draft for review, not an outbound or published asset. Anything published runs through the relevant publishing skill.
- FIREWALL: if the question concerns an active client, read and write only within that client's folder under `Clients/{slug}/`. No cross-client reads.
- Record the access date for every source. A claim with no date and no source does not enter the report.

## Red flags
- A number, quote, or statistic in the draft whose cited URL never appears in the fetch log · that citation was laundered from a snippet, a summary, or memory.
- Citing a research-house figure without having read the page it lives on, especially when a search summary already offered a convenient number.
- A confidence tag outside {high, medium, low}, or a claim carrying no tag at all.
- The adversarial check refuting or confirming a claim using sources this run never fetched.
- An unfetchable source (403, paywall, timeout) still standing behind a claim instead of being replaced or the claim downgraded to unverified.
- Three votes that trace back to one press release wearing three domains.

## Verification
- [ ] Every URL cited in the report appears in `data/search-results.md` AND has a recorded successful fetch with extracted claims in `data/claims.md`.
- [ ] Every number and statistic in the report was located verbatim (or by explicit computation shown) on its cited page during this run.
- [ ] Every claim carries exactly one tag from {high, medium, low} plus a one-line reason; zero hybrid tags; zero untagged claims.
- [ ] Unfetchable sources are named as such, and no claim rests solely on one.
- [ ] The 3-vote check names its sources per vote, all fetched, organizationally independent.
- [ ] The report's summary contains no framing (an outlier, a 2x disagreement, a trend) that rests on a claim failing any check above.

## Rationalizations
| Rationalization | Reality |
|---|---|
| "The search summary already gave me the number, fetching the page is a formality." | The measured failure: a $4.8B figure attributed to a page that says $2.46B. The summary is a paraphrase by a model, not the page. Fetch it or lose the claim. |
| "The page will not load, but the snippet looked solid, so the cite stands." | An unfetchable page supports nothing. Find the fact elsewhere or ship the claim as unverified with the failure named. |
| "Medium-low captures my uncertainty better than the three tags." | Off-scale tags break every consumer that sorts by confidence. Pick low and put the nuance in the one-line reason. |
| "One blanket access date covers the whole report." | Fine for the report header; not for load-bearing claims, whose evidence can change under you. Date the ones a decision rests on. |
| "It is a well-known figure, everyone cites it." | Well-known is not fetched. The claim enters through a page this run read, or it enters as unverified. |

## References
- `_system/rules` for voice and guardrail rules.
- `Library/styles/brand-voice.md` for voice.
- `_system/connectors.md` for optional search and fetch connectors.
- `Memory/kpi-ledger.md` for the append-only ledger format.
