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
| `people(email)` | resolve a person to the store's user |
| `page(parent, title, body)` | create a document page (the convene package) |
| `log(entry)` | write a Helper log row (`references/helpers.md`) |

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
| log | `notion-create-pages` on `helper_log_db` | `create_page` | `API-post-page` |

Which column applies follows `notion_mode` in config (`references/information-architecture.md`,
"Mode summary"). The hosted bridge is the path to a Notion workspace that is not the
person's own (Northfield in Jon's workspace).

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

### Granola (built)

| Operation | Tool |
|---|---|
| recent | `search_meetings` with `from_date` (and `participant`) |
| get | `get_meetings` |
| transcript | `get_meeting_transcript` |
| search | `search_transcripts` with `meeting_ids` |
| upcoming | `search_meetings` with a future `to_date` (returns `upcoming_meetings`, `evt_` ids) |
| prep | `update_private_notes` with the `evt_` id and `purpose: prep` |

Known limit (checked 2026-12-14 from the tool's own description): `prep` writes the
convener's private notes, which other attendees do not see. So convene prep always also
writes the package as a state-store page and puts its link in the calendar invite's
description when a calendar connector is present, else in the convene's Tasks row.

Meeting id for dedupe (`references/helpers.md`, "One write per source"): the Granola
public note id (`not_...`).

### Avoma (listed, not built)

Recorded at onboarding; meeting intake skips Avoma meetings with one line saying so.

## The CRM contract

| Operation | Meaning |
|---|---|
| `account(name)` | find or create an account (company) |
| `contact(email or name)` | find or create a person |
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
