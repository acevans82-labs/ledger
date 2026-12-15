# Contracts: state store, recorder, CRM

Core skills talk to three contracts, never to a product directly (plan decision 22).
Each contract is a short list of operations. An implementation maps each operation to
tool calls. Built in 2.0: Notion (state store), Granola (recorder), Attio and Notion-CRM
(CRM). Listed, not built: ClickUp, Avoma, Salesforce. A venture choosing a listed one is
told so at onboarding and keeps the seam; nothing breaks, the feature is just absent.

Which implementation a venture uses is in `.ledger/config.md`, `## Ledger 2.0`:
`state_store`, `recorder`, `crm`.

## The state-store contract

| Operation | Meaning |
|---|---|
| `find(db, filter)` | query a database by its config key (`goals_db`, `milestones_db`, ...) |
| `get(row)` | read one row with its properties |
| `create(db, props)` | create a row; returns its id |
| `update(row, props)` | change properties; never renames or removes a property |
| `comment(row, text, mention)` | a comment on the row that mentions a person (the nudge) |
| `people(email)` | resolve a person to the store's user, by the matching ladder below |
| `page(parent, title, body)` | create a document page (the convene package) |
| `log(entry)` | write an Agent log row (`references/helpers.md`) |
| `comments(row, resolved)` | read a row's comment threads, resolved ones too when asked, each with its author and time (2.0.3) |
| `cite(item)` | for a row, a comment or a thread: a link that opens it, and its author with how known (2.0.3) |

### Notion (built)

| Operation | Tool (official connector) | Tool (hosted bridge) | Tool (repo bridge, raw API) |
|---|---|---|---|
| find | `notion-query-data-sources` | `query_data_source` | `API-post-database-query` |
| get | `notion-fetch` | `fetch_page` | `API-retrieve-a-page` |
| create | `notion-create-pages` | `create_page` | `API-post-page` |
| update | `notion-update-page` | `update_properties` | `API-patch-page` |
| comment | `notion-create-comment` | `create_comment` | `API-create-a-comment` |
| people | `notion-get-users` | (not exposed; match by name, say so) | `API-get-users` |
| page | `notion-create-pages` | `create_page` + `append_blocks` | `API-post-page` |
| log | `notion-create-pages` on `agent_log_db` | `create_page` | `API-post-page` |
| comments | `notion-get-comments` with `include_resolved` | `fetch_comments` | `API-retrieve-a-comment` (unresolved threads only) |
| cite | row: the page URL; thread: the comment `url` the read returns (`notion-get-comments` gives it per comment), copied, never typed; only where no url is returned, the page URL plus `?d=<discussion id without dashes>` built by code from the returned id (Notion's own comment link form, checked 2026-12-15; a hand-typed id dropped characters in the 2.0.5 live test); author: `created_by` | page URL; author not returned | page URL; author from the comment's `created_by` |

Notion keeps a resolved thread until someone deletes it or trashes its page; the connector
reads it with `include_resolved` and its `?d=` link still opens it (both checked
2026-12-15); the raw API returns unresolved threads only. The Agent log copy (`references/helpers.md`, "Evidence and citations")
is what survives either way.

Which column applies follows `notion_mode` in config (`references/information-architecture.md`,
"Mode summary"). The hosted bridge is the path to a Notion workspace that is not the
person's own (Northfield in Jon's workspace).

### People matching (2.0.1)

Every skill and helper that links a person (an owner, a gate's Owner, a CRM contact) uses
one ladder, in order:

1. **Email** matches the store's user or the contact: certain.
2. **Phone** matches: certain.
3. **Full name plus context** (same company, same venture role): certain.
4. **Name only:** certain only when that name is unique in the venture's `## People` list
   in `.ledger/config.md`; otherwise a candidate. (The hosted bridge exposes no users, so
   this rung is where most bridge matches land.)
5. **First name only, a similar name, or several candidates:** a candidate.

A candidate is linked (the best one, never two) with Review set and the runner-up named in
the log's Evidence, except in an Owner field anything chases by text (Tasks gate rows,
Milestones): there a candidate is never written; the Owner stays blank, Review is set, and
the best and runner-up are named in the row's evidence (2.0.1). No match: live, ask the person in the session whether to add them and
what details matter; unattended, leave the link blank and park the question
(`references/helpers.md`, "Live or unattended").

### ClickUp (listed, not built)

Setup records the choice, says "ClickUp is listed, not built; your venture will use
Notion until it is", and sets `state_store: notion`.

## The recorder contract

| Operation | Meaning |
|---|---|
| `recent(since, attendees)` | meetings since a time, optionally with given attendees |
| `get(meeting)` | notes, attendees, date |
| `transcript(meeting)` | the verbatim transcript with speakers |
| `search(meeting, words)` | find passages (used for decider yes attribution) |
| `upcoming(days)` | scheduled meetings ahead (for convene prep) |
| `prep(upcoming, markdown)` | put prep material where the convener sees it |
| `cite(meeting, time)` | a link that opens the meeting (at the moment, where the product can), and who the speaker at that time was, with how known (2.0.3) |

### Granola (built)

| Operation | Tool |
|---|---|
| recent | `search_meetings` with `from_date` (and `participant`) |
| get | `get_meetings` |
| transcript | `get_meeting_transcript` |
| search | `search_transcripts` with `meeting_ids` |
| upcoming | `search_meetings` with a future `to_date` (returns `upcoming_meetings`, `evt_` ids) |
| prep | `update_private_notes` with the `evt_` id and `purpose: prep` |
| cite | the note URL `get_meetings` returns; Granola has no link to a moment, so the transcript time goes in Evidence; speaker labels give `high` only when a label is matched to a person |

Known limit (checked 2026-12-14 from the tool's own description): `prep` writes the
convener's private notes, which other attendees do not see. So convene prep always also
writes the package as a state-store page and puts its link in the calendar invite's
description when a calendar connector is present, else in the convene's Tasks row.

Meeting id for dedupe (`references/helpers.md`, "One write per source"): the Granola
public note id (`not_...`).

### Avoma (listed, not built)

Recorded at onboarding; meeting intake skips Avoma meetings with one line saying so.

## Swapping a product (2.0.3)

Granola, Notion and Attio are defaults, not requirements. No helper or routine names a product's tools; evidence, citations and authorship come through
`cite` and `comments`. Setup, migrate and the doctor still name Notion tools directly: a
new state store also needs its own branch there. Adding a product means filling its table here:

- **A recorder** (Avoma, Fireflies, Zoom, Otter, Fathom): map `recent`, `get`,
  `transcript` with speakers, `search`, `upcoming`, and `cite`. Most of these link to a
  moment in the recording; use it. This is a small build.
- **A state store** (ClickUp, Airtable, Linear): each Ledger database becomes a list or
  table with the same fields, comments map to the product's comment threads (ClickUp has
  assigned comments that resolve), `people` maps to its members, and `cite` to its task
  and comment links. This is a large build: every database, view and seed in
  `references/notion-schema.md` needs its counterpart, and the doctor's checks need theirs.
- **Messages** (Beeper, iMessage, Slack, WhatsApp): `cite` is the message link where the
  app has one; otherwise Source link is blank, Source id is the message id, and the
  excerpt is the record.

## The CRM contract

| Operation | Meaning |
|---|---|
| `account(name)` | find an account (company) by domain, else name; create only when none matches (`references/helpers.md`, no duplicates) |
| `contact(email or name)` | find a person by the matching ladder below; create only on no match, and never from a name alone in an unattended run |
| `deal(account)` | open opportunities for an account |
| `note(record, text)` | attach a note |
| `task(record, text, owner, due)` | create a to-do on a record (the later cascade, plan decision 22) |
| `pipeline()` | counts by stage, for readouts and the numbers helper |

### Attio (built, default when connected)

| Operation | Tool |
|---|---|
| account | `search-records` (object companies), else `create-record` |
| contact | `search-records` (object people), else `create-record` |
| deal | `list-records` (object deals) filtered by company |
| note | `create-note` |
| task | `create-task` |
| pipeline | `run-basic-report` or `list-records-in-list` grouped by stage |

Writes to Attio follow the confidence rule and the helper's allow-list like any other.

### Notion-CRM (built)

Three databases under the venture's Ledger page, created by ledger-setup only when
`crm: notion-crm`: **Ledger Accounts** (Name, Domain, Stage, Owner, Notes), **Ledger
Contacts** (Name, Email, Phone, Account relation, Role, Last touch), **Ledger Deals**
(Name, Account relation, Stage, Value, Close date, Owner). Operations map to the
state-store contract on those databases. The 1.x Partners database stays as it is and is
not migrated into it.

### Salesforce and others (listed, not built)

Recorded; the seam stays. Cascading account tasks into Salesforce (Brightwater) is a later
nuance and must not be built in a way that blocks it.
