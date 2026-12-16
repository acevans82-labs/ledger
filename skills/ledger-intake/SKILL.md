---
name: ledger-intake
description: Comb a venture's pre-existing content before or during discovery. Locates sources (local folders, Google Drive, Notion pages, spreadsheets, email threads the user points at), inventories every item, classifies it, decides keep/merge/archive with the user via buttons in batches, lands kept items in the venture repo and the Notion Intake database, and extracts facts that pre-answer the discovery interview. Use when a business already has folders, contracts, spreadsheets, or old plans lying around, and especially on the Existing Business, Takeover, and Turnaround routes. Also trigger when the user says things like "run intake", "comb my files", "here are my old docs", "inventory what we have", "go through the Drive folder", "pull in the spreadsheets", "what is in this folder", "sort out the old business docs", or when ledger-discovery asks for intake before Stage 1. Not for a recorded meeting or call (ledger-helpers, Meeting intake).
---

# Ledger-Intake Skill

> **The Ledger leads (2.0.7; overrides anything below where they differ; `references/journey.md`).** Three kinds of question only (`references/journey.md`, "How the Ledger asks"): **one choice**, a single multiple-choice question in ask mode with the recommended option first and marked; a **quick batch**, several quick-hit questions in one turn, each with an ID, options lettered with one marked recommended, so the person dictates every answer in one reply ("1A, 2C, 3: Dana Ruiz"); or a **story**, one open question alone in its turn that asks the person to dictate at length ("be as verbose as you like") and lists what to cover. Choose the lightest kind that gets the answer. **Later** is always an option, with the date it comes back, on every turn that asks anything, batches included. Defaults are offered as a lettered option ("Z. Use the recommended answers"), never as a word to type. Never hand the person a phrase to type or a new thread to open in order to continue: offer the next step as a yes ("Start discovery now? **Yes** / **Later**") and run it in this session on yes; a chip or a new thread only when the person asks for one. A gate below that names a phrase (for example "ready to generate canon") is passed by the person's yes to the offered question. Show what will be written, then write on yes: the playback lists every file and row, bookkeeping included (`.ledger/setup-state.md`, `~/.claude/ledger/registry.md`, a README edit), and nothing outside it is written; a choice the person never answered is set only when the playback showed its default. When the person answers only "OK" or "what now", restate the pending question in one line with its default. Never a numbered list of story questions to answer together: a story question stands alone; a batch holds only quick-hit questions with IDs. Never end a turn on "nothing else is pending": offer the next unfinished journey step, or when every step is done, the next date something will happen and one question ("Anything else before Monday's convene?").

> **Layout first (2.0).** Read `references/layout.md` before anything else. On a 1.x venture (`.bdlc/config.md`, no `.ledger/`) read every `.ledger/` path in this skill as `.bdlc/` and `~/.claude/ledger/` as `~/.claude/bdlc/` when the former is absent, and run exactly the 0.12.0 behavior: no 2.0 database, no DCI regeneration, no forecast ladder, no vaults.

## Purpose

A business that is becoming real almost always arrives with a pile: a lease in Drive, a lead list in a spreadsheet, a half-written plan in Notion, a contractor's quote in an email thread, three copies of the same logo. Intake turns the pile into an inventory, decides with the user what survives, lands the survivors where Ledger can read them, and pulls out the facts that would otherwise be asked again in the discovery interview. It runs before ledger-discovery Stage 1 by default (mandatory on the Takeover route, strongly recommended on Existing Business and Turnaround), and can be re-run any time a new pile appears.

The principle is "nothing lost, nothing moved without asking, nothing secret copied." Intake never deletes an original and never relocates a file outside the venture without a button press.

## Trigger phrases

Trigger phrases are in the frontmatter description. "Run intake" starts the full run. "Intake this folder" / "intake this spreadsheet" / "add these to intake" runs the same steps against one source and appends to the existing inventory. ledger-discovery invokes this skill by name before Stage 1 when the route calls for it.

## Preflight

1. Confirm the venture: `.ledger/config.md` exists in the current repo and names the operator, mentor, and investor. If not, route to ledger-setup first; intake has nowhere to land without a venture repo.
2. Confirm `docs/intake/` exists (ledger-setup scaffolds it). Create it if missing.
3. Probe the connectors the user's sources need: Notion MCP (required for the Intake database rows), Google Drive MCP (if any source is in Drive), Gmail (if any source is an email thread). A missing connector does not block the run; that source is listed as "not reachable, needs connector" in the inventory and reported at the end as the user's to-do.
4. Read `docs/intake/inventory.md` if it exists. Re-runs append and update; they never rebuild from scratch, and items already decided keep their decision.
5. Read the driver/operator mode from `docs/discovery/venture-config.md` if discovery has started. Classification decisions go to whoever is driving; facts that pre-answer the interview are attributed to the document, not a person.

## The run

### Step 1: Locate sources

Ask the user, as a short list, where the pile lives. Accept any mix of:

- Local folders (absolute paths; walk them recursively, skipping `.git`, `node_modules`, and OS junk)
- Google Drive folders or files (via the Drive connector: `search_files`, `get_file_metadata`, `read_file_content`)
- Notion pages or databases (via the Notion connector: `notion-search`, `notion-fetch`)
- Spreadsheets (local `.xlsx`/`.csv`, Drive Sheets, Notion databases; read the headers and the first rows, never assume the schema)
- Email threads the user points at by subject, sender, or date range (via the Gmail connector: `search_threads`, `get_thread`); intake reads what the user named, never a whole mailbox
- Anything pasted into the session

Write the source list to the top of `docs/intake/inventory.md` under "Sources" with the date and the reachability of each. Ask for a button before reading a source that was not explicitly named: "Read it" / "Skip it".

**Per-source handling:**

| Source kind | How it is read | What counts as one item |
|---|---|---|
| Local folder | recursive walk; text and PDF read directly; images noted by name and dimensions; archives (`.zip`) listed by contents but not extracted unless asked | each file |
| Google Drive | `search_files` scoped to the folder; `read_file_content` for Docs, Sheets (as CSV), Slides (as text); `get_file_metadata` for binaries | each file; a Sheet with multiple tabs is one item with tabs listed in the gist |
| Notion page | `notion-fetch` the page; child pages are walked one level deep and listed; a database is read via `notion-query-data-sources` for headers and first 20 rows | each page; a database is one item |
| Spreadsheet | headers and first rows read; row count recorded; money columns noted; never assume what a column means from its name alone, say what the values look like | the workbook |
| Email thread | `search_threads` by the subject, sender, or date the user gave; `get_thread` for the messages; attachments listed by name | the thread; each kept attachment becomes its own row |
| Pasted text | written to `docs/intake/pasted/<date>-<n>.md` as found | each paste |

### Step 2: Inventory every item

For every file, page, sheet, or thread found, write one row to `docs/intake/inventory.md`:

| # | Name | Location | Kind | Date | Gist |
|---|---|---|---|---|---|

- **Name:** the file or page title as found.
- **Location:** the absolute path, Drive file id and link, Notion page URL, or Gmail thread id.
- **Kind:** the file type as observed (pdf, xlsx, gdoc, notion-page, email-thread, image, ...).
- **Date:** last modified where available; the thread's latest message for email.
- **Gist:** one line, in plain English, of what the item actually is, from reading it, not from its name. "Lease for 412 Oak, 12 months from 2025-03, $1,850/mo" beats "lease.pdf".

A filled row looks like:

| # | Name | Location | Kind | Date | Gist |
|---|---|---|---|---|---|
| 7 | Oak St lease.pdf | drive:1aB3...(link) | pdf | 2025-02-28 | Lease for 412 Oak, 12 months from 2025-03-01, $1,850/mo, landlord R. Alvarez, sublet requires written consent |
| 8 | contractors (1).xlsx | /Users/k/Desktop/contractors (1).xlsx | xlsx | 2025-11-04 | 38 rows: company, contact, phone, "sent families?" yes/no column; 6 marked yes |
| 9 | Re: Smith family placement | gmail:thread 18c4...| email-thread | 2025-10-12 | Adjuster (State Farm, J. Park) confirms 60-day direct-bill at $4,200/mo for the Smiths; attachment: authorization form |

Large piles are inventoried in batches of 25 with a progress line per batch. Items the agent cannot open (encrypted, corrupt, a format with no reader) get Gist "could not open: <reason>" and are reported at the end. Duplicate detection happens here: identical content or the same name with the same size lands as one row with all locations listed.

### Step 3: Classify

Assign every row one class:

| Class | Examples |
|---|---|
| contract/lease | leases, partner agreements, signed quotes, NDAs, insurance policies |
| financial | bank statements, P&L, invoices, a spreadsheet with money in it, tax filings |
| lead or partner list | contractor lists, adjuster contacts, realtor spreadsheets, past customers |
| marketing/content | listings, logos, site copy, brochures, photos, social posts |
| process doc | checklists, SOPs, onboarding notes, how-we-do-it pages |
| legal/entity | formation docs, EIN letters, licenses, permits, registered-agent mail |
| plan | a business plan, a pitch deck, a project plan or task list, an old strategy doc |
| council | a council effort the person pointed at (2.0.7): its `brief.md`, each round's ledger and dashboard, its consults. Linked, never copied; one inventory row per round and per consult, dated; its scores and verdicts are claims to confirm in the interview, never facts. Read-only: the Ledger never writes into a council workspace from intake |
| contacts | an address book export, a CRM contact list, a contacts connector read: rows become Partners/People only for the people the person confirms belong to this venture (shown as a list first, then **Add these** / **Pick some**) |
| junk/duplicate | empty files, OS artifacts, exact duplicates, abandoned drafts with nothing in them |

Add a Class column to the inventory. When a row fits two classes, pick the one discovery needs more (a signed quote is contract/lease, not financial). Flag rows the agent is unsure about for the user in Step 4.

### Step 4: Decide keep / merge / archive, in batches, with buttons

Present the inventory to the user in batches of 10 to 15 rows, grouped by class, each batch as a compact table followed by one button question: "Keep all" / "Archive all" / "Decide per item". Per-item decisions offer "Keep" / "Merge into ..." / "Archive" / "Skip for now".

- **Keep:** the item is authoritative and Ledger will read it. It lands in Step 5.
- **Merge:** two or more items say the same thing (three versions of the lead list, two drafts of the plan). The user picks the survivor; the others are recorded as merged-into with their locations preserved. Merging is a decision in the inventory, never a file operation on the originals.
- **Archive:** the item stays where it is, is recorded in the inventory, and is not landed. Archive is the default for junk/duplicate.
- **Skip for now:** no decision yet; re-runs re-present it.

A batch looks like:

> **Batch 2 of 5: financial (9 items).**
>
> | # | Name | Date | Gist |
> |---|---|---|---|
> | 12 | Jan statement.pdf | 2026-01-31 | Chase checking, Jan 2026: $6,100 in (two deposits labeled State Farm), $4,300 out |
> | 13 | Jan statement (copy).pdf | 2026-01-31 | exact duplicate of #12 |
> | ... | | | |
>
> Suggested: keep 12, 14 to 20; archive 13 (duplicate of 12).
>
> [Keep as suggested] [Archive all] [Decide per item]

The suggestion is the agent's; the button is the user's. "Keep as suggested" records the suggested decision per row.

Write the decision and the date into a Decision column. In driver-≠-operator mode, record who decided. Never decide on the user's behalf; a batch with no answer stays "Skip for now".

### Step 5: Land kept items

For every Keep row:

1. **Canonical copy or link in the venture repo.** Small text-like items (markdown, small PDFs, CSV exports of sheets, the text of an email thread) are copied into `docs/intake/<class>/<slug>.<ext>`. Large binaries, live spreadsheets, and Notion pages the user still edits are linked, not copied: a `docs/intake/<class>/<slug>.md` stub with the location and the gist. Ask before copying anything over 5 MB. Never modify the original.
2. **One Notion Intake database row** per kept item, per `references/notion-schema.md`: name, class, original location, repo path or link, date, gist, decision, venture tag. Merged-into items get one row for the survivor with the merged sources listed.
3. Update the inventory row with the landing path and the Notion row URL.
4. **Commit and push the landed batch** (0.11.0): after each batch of Keep rows lands, commit and push with the commit-and-push block from `references/sync-discipline.md` (`git status --short`, read it; stage by name; commit; `git push origin main`; `git status -sb` clean). Intake runs over several sittings; a landed item that is on one laptop and not on origin has not landed. The Notion Intake rows and the push are one step.

Email threads land as a markdown transcript (sender, date, body, attachments listed by name) with the thread id at the top; attachments are landed individually as their own rows if kept.

### Step 6: Extract facts that pre-answer the interview

Read every kept item against `references/business-plan-checklist.md` (plugin root). For each checklist question a document answers, write a line to `docs/discovery/venture-config.md` under a heading "Intake-derived facts (confirm in Stage 1)":

```
- <checklist item>: <the fact> (source: docs/intake/<class>/<slug>, dated <date>) - intake-derived, confirm in Stage 1
```

Typical extractions: entity name and formation date; lease terms and expiry; signed partner commitments with counterparty and date; price points actually charged; monthly revenue and cost figures with the month; the customer or partner count; licenses held and their expiry; the operator's existing process steps. Every fact names its source document. A fact that two documents disagree on is written as both, flagged "conflict", and becomes an `unconfirmed` row in `docs/canon/assumptions.md` if that file exists yet.

These are pre-answers. ledger-discovery Stage 1 presents each one to the operator with a Confirmed / Wrong / Not sure button; intake never marks anything confirmed.

### Step 7: Sensitive-data sweep

Before landing, every kept item is scanned for the patterns below. A hit blocks the copy (rule 3) and produces a flag line in the report. The scan runs on content, not file names, so a file called "notes.txt" that holds a routing number is caught.

| Pattern | Treated as | Landing |
|---|---|---|
| Social Security or other government ID numbers | PII, blocking | not copied; row says "contains government ID" |
| Bank account or routing numbers, full card numbers | financial credential, blocking | not copied; row says "contains account numbers" |
| Passwords, API keys, tokens, "login:" lines | credential, blocking | not copied; row says "contains credentials" |
| Dates of birth paired with names | PII, blocking | not copied |
| Names with phones and emails (a lead list) | business contact data, allowed | landed; Notion row tagged `contains-contact-data`; report says so |
| Dollar amounts, addresses, company names | business data, allowed | landed |

When a blocked item is also important (a lease with the landlord's SSN on page 9, a bank statement the interview needs), say exactly that: where the sensitive data sits, and that a redacted copy made by the user would be landed on the next run. The agent does not make the redaction itself, since it cannot verify its own redaction of a PDF.

### Step 8: Report

End with a short report: items found, kept, merged, archived, skipped; every item the agent could not open; every source it could not reach and which connector would fix that; every PII or credential flag raised in Step 7; and the count of interview items pre-answered. Then the ending (0.10.0): when discovery has not run yet, the next role is a HANDOFF - spawn the chip via `spawn_task` (`title` EXACTLY `{venture} · discovery *`, `cwd` = the venture checkout, `tldr` the imperative phrase, a lean prompt naming this thread's exact title as the predecessor and telling the successor its birth title and that the predecessor owns it), arm the repair pass, and end with the form-4 footer pointing at the chip (`references/thread-naming.md`). When intake was dispatched mid-discovery, the footer stays a form-2 phrase ("ready for the interview") back to the discovery thread that dispatched it.

The report's shape:

> Intake for Harbor Lane, 2026-08-22.
>
> Found 63 items across 3 sources (Drive folder "AH biz", Desktop folder, 4 Gmail threads). Kept 31, merged 6 into 3, archived 24, skipped 2.
>
> Landed: 28 copies and 3 links in docs/intake/, 31 Notion Intake rows.
>
> Not copied (sensitive): #22 "W9 Alvarez.pdf" contains a taxpayer ID; #40 "bank login.txt" contains credentials. Both left in place.
> Could not open: #51 "old plan.pages" (no reader). Not reachable: the Pipedrive export the thread mentioned (connector not authorized).
> Contact data landed: #8 contractors list (38 contacts), tagged.
>
> Pre-answered 14 interview items in docs/discovery/venture-config.md, all marked "confirm in Stage 1". Two conflicts flagged (monthly revenue: statement says $6,100, plan doc says $8,000).
>
> **Next:** click the new **harbor-lane · discovery** chip below and choose **Start locally**; Stage 1 will confirm the 14 pre-answers with Kira.

## Re-runs and mid-discovery additions

Intake is append-only across runs. A second "run intake" or an "intake this folder" during discovery:

- Re-walks only the sources named this time (plus any previously unreachable source that is now reachable, if the user says so).
- Adds rows for new items; updates Date and Gist for items whose content changed, and says so; never changes a recorded decision.
- Re-runs Step 6 and appends new pre-answers; a pre-answer the operator already confirmed in Stage 1 is never overwritten, and a new document that contradicts a confirmed fact lands as an `unconfirmed` conflict row in `docs/canon/assumptions.md` with both sources.
- If discovery is past Stage 2 (canon locked), any fact intake finds that would change canon is written to the Assumptions Register and flagged for ledger-closeout or ledger-replan, never applied to canon directly.

## Rules

1. **Never delete originals.** Intake has no delete action. Archive means "leave it and record it." Even junk stays where it is.
2. **Never move files outside the venture without asking.** Landing copies into `docs/intake/`; it never moves, renames, or reorganizes the source folder, Drive, or Notion. If the user wants the original folder tidied, that is their action, offered as a button with the exact plan stated first.
3. **Flag PII and credentials; do not copy them.** Old docs carry SSNs, bank account and routing numbers, card numbers, passwords, API keys, tenant IDs, and the like. When found: do not land the item, record the row with "contains <kind of sensitive data>; not copied", tell the user where it is, and let them decide whether a redacted version should be made by hand. Lead lists with names, phones, and emails are business data and may be landed, but the report says so and the Notion row is tagged `contains-contact-data`.
4. **Tell the user what was skipped.** Every unopened, unreachable, skipped-for-now, or not-copied item appears in the final report by name. Silence is never the answer for an item the agent saw.
5. **Read what was named, not the whole world.** An email source is the threads the user pointed at; a Drive source is the folder given. Intake does not go looking through adjacent mailboxes, drives, or workspaces.
6. **Inventory before judgment.** Classification and decisions come after every item has a row. A decision made on a half-inventoried pile gets remade.
7. **Content in the repo, state in Notion.** The Intake database holds pointers, classes, and decisions; the landed file or link holds the content.
8. **Pre-answers are not answers.** Every extracted fact carries "intake-derived, confirm in Stage 1" and its source. The operator confirms in discovery.
9. **Idempotent re-runs.** A second run against the same sources changes nothing already decided and only adds new items.
10. No em-dashes.
10a. **Every landed batch pushes** (`references/sync-discipline.md`). `git add -A` only after `git status --short` was printed and read; a ` 2.pdf` or `conflicted copy` duplicate in `docs/intake/` is never staged.
11. **The next-step footer (every turn).** End every human-facing turn with the single next human action as the absolute last content, per `references/next-step.md` (plugin root). Turns ending in buttons are exempt.
12. **Cite and define (every turn).** No bare IDs or rule names in prose for the human; every mention carries its gist, per `references/cite-and-define.md` (plugin root). Business terms get their plain-English gloss from `references/plain-english.md`.

## Outputs summary

- `docs/intake/inventory.md`: sources, one row per item with name, location, kind, date, gist, class, decision, landing path, Notion row
- `docs/intake/<class>/<slug>.*`: canonical copies or link stubs for kept items
- Notion: one Intake database row per kept item (venture-tagged)
- `docs/discovery/venture-config.md`: "Intake-derived facts (confirm in Stage 1)" section
- `docs/canon/assumptions.md`: conflict rows, if the file exists
- The final report in the session, including every skipped, unopened, unreachable, and not-copied item

## What this skill does NOT do

- Does not run the interview or write canon (ledger-discovery).
- Does not delete, move, rename, or reorganize any original, anywhere.
- Does not copy credentials, government IDs, or financial account numbers into the repo or Notion.
- Does not search mailboxes, drives, or workspaces beyond the sources the user named.
- Does not decide keep/merge/archive on its own; every decision is a button the user pressed.
- Does not create the Notion Intake database (ledger-setup does); if it is missing, intake lands repo-side and reports the gap.
