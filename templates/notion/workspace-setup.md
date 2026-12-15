# Notion workspace setup: the calls ledger-setup makes

Step-by-step, executable, in an order that respects relations. The full property schema
is `references/notion-schema.md` (by name: it is the authority when this file and it
disagree). Tool names below are the Notion MCP connector's (`notion-search`,
`notion-fetch`, `notion-create-pages`, `notion-create-database`, `notion-update-data-source`,
`notion-update-page`, `notion-create-view`, `notion-get-teams`, `notion-get-users`).

Principles: everything is created under one Ledger top-level page in the RIGHT workspace
(the houses-not-rooms doctrine, `references/information-architecture.md`). A
backstop-owned shared venture (`notion_mode: bridge`, `workspace_owner: backstop` or
absent) gets its databases under the Ledger page of the VENTURE WORKSPACE, reached
through the repo bridge; an owner-hosted shared venture (`notion_mode: bridge`,
`workspace_owner: operator`) gets them under that venture's own Ledger page in the
OPERATOR-OWNER's personal workspace, also reached through the repo bridge, one page and
one integration per venture; a solo venture (`notion_mode: connector`) gets them under
the Ledger page of the owner's personal workspace, and that one page serves every solo
venture, each row tagged with its Venture relation. Never create anything
inside the owner's other databases (Recall stays unpolluted; the only bridge is one link
FROM Recall's Ventures database TO the venture's Ledger page, and that link is the owner's
to add). Every step is idempotent: probe, then create only what is missing, then record
ids in `.ledger/config.md`.

## Step 0: Idempotence probe

1. Confirm the target workspace first: `notion_mode` and `workspace_name` from
   `.ledger/config.md`. Bridge mode probes THROUGH the repo bridge (the `.mcp.json` server)
   so every call below lands in the venture workspace; connector mode uses the official
   connector and lands in the personal workspace. A bridge that does not answer stops the
   run here (ledger-setup's bridge items create it).
2. If `.ledger/config.md` already has `ledger_page_id` and every `*_db` id: `notion-fetch`
   each id. All resolve -> skip to Step 5 (register the venture). Any missing -> continue,
   creating only the missing pieces.
3. Otherwise `notion-search` for a page titled `Ledger` (and, as a fallback, data sources
   titled `Ledger Ventures`). Exactly one hit -> adopt it and fetch its child databases by
   title. Several hits -> stop and ask the human which one; never create a duplicate.

## Step 1: The top-level page

`notion-create-pages` with parent = the workspace root (the venture workspace in bridge
mode, the personal workspace in connector mode) and title `Ledger`. Body: one paragraph
("State store for Ledger ventures. Written by sessions, read by humans. Content lives in
each venture repo."), then a heading per database (added as the databases are created).
Record `ledger_page_id`.

## Step 2: Databases with NO relations first (order matters)

Each: `notion-create-database` with parent = `ledger_page_id`, the title below, and the
properties listed. Title property is always `Name`. Record each id in `.ledger/config.md`.

| Order | Title | Config key | Properties (beyond Name) |
|---|---|---|---|
| 2.1 | Ledger Ventures | ventures_db | Slug (text), Repo (url), kind (select: business, mission), Route (select: fresh-idea, existing-business, takeover, turnaround), Operator (person), Mentor (person), Investor (person), Status (select: discovery, active, paused, closed), stage (select: hobby, Hypothesis, Proof, Repeatable, Scalable, Investable, Sustainable, Endowed), Stage earned at phase (number), Current phase (number), Config path (text), Created (created_time), Watchdog heartbeat (date), Watchdog note (text) |
| 2.2 | Ledger Partners | partners_db | Type (select: contractor, adjuster, realtor, customer, vendor, advisor, other), Company (text), Status (select: none, warm, signed, churned), Email (email), Phone (phone), Source (select: agent-observed, operator-reported), CRM id (text), Notes (text) |
| 2.3 | Ledger Intake | intake_db | Found at (text), Classified as (select: venture, goals, market, offer, economics, operations, legal, thesis, partners, procedure, unrelated), Decision (select: keep, merge, archive), Landed at (text), Confidence (select: high, medium, low) |

## Step 3: Databases that relate to Ventures and Phases

| Order | Title | Config key | Properties (beyond Name) |
|---|---|---|---|
| 3.1 | Ledger Phases | phases_db | Venture (relation -> Ventures, two-way), Number (number), State (select: scoped, active, gate-pending, closed), Target end (date), Budget (number), PRD path (text), Gate metrics (text), Kill criteria (text), earns_stage (select: Hypothesis, Proof, Repeatable, Scalable, Investable, Sustainable, Endowed, none), Stage decision (select: promote, hold, demote), Closed on (date) |
| 3.2 | Ledger Epics | epics_db | Venture (relation -> Ventures), Phase (relation -> Phases, two-way), Number (text e.g. 0.2), Type (select: Build, Outreach, Research, Setup, Content, Finance/Legal), State (select: scoped, planned, in-review, approved, in-progress, waiting-external, accepted, parked, killed), Owner (person), Tier (select: decide-and-inform, decide-with-review, escalate), Target date (date), Time-box end (date), Waiting since (date), Waiting on (text), Gate contribution (text), Mode (select: operator-does/agent-coaches, agent-drafts/operator-approves), Prompt path (text), Plan path (text), Critic passes (number), Last critic verdict (select: APPROVED, REVISE, ESCALATE), Last critic at (date), Needs human (checkbox), Escalation reason (text), NDLC repo (url), NDLC PR (url); after 3.2 exists: Blocked by (relation -> Epics, self, two-way as Blocks) |
| 3.3 | Ledger Tasks | tasks_db | Venture (relation -> Ventures), Epic (relation -> Epics, two-way), Owner (person), Requested by (person), Status (select: todo, doing, waiting, done, dropped), Kind (select: action, gate), Gate type (select: approve-epic, escalation-door, gate-vote, stage-decision, overrule-ruling, canon-patch, graduation, confirm-answers, confirm-terms, tier-decision, other), Phrase (text), Points to (url), Due (date), Gate since (date), Answered (date), Snoozed until (date), Chase count (number), Source (select: plan, acceptance, pending-action, readout, critic, closeout, discovery, replan, validate, coach, solo, scoping, inbox, watchdog, helper, convene), Notes (text); after 3.3 exists: Blocked by (relation -> Tasks, self, two-way as Blocks); after 3.4 exists: Decision (relation -> Decisions); after 2.2 exists: Phase (relation -> Phases, two-way) |
| 3.4 | Ledger Decisions | decisions_db | Venture (relation -> Ventures), Epic (relation -> Epics), Id (text e.g. D-014), Tier (select, as Epics.Tier), Status (select: proposed, awaiting-review, decided, superseded), Proposed by (person), Decided by (person), Decided on (date), Cost (number), Reversible (select: yes-cheaply, yes-at-cost, no), Log path (text), Category (select: seeded from docs/governance/decision-rights.md's categories plus epic-acceptance, escalation, phase-gate, stage, overrule, graduation, deal-terms, canon changes) |
| 3.5 | Ledger Assumptions | assumptions_db | Venture (relation -> Ventures), Id (text e.g. A-07), Status (select: unconfirmed, confirmed, refuted), Evidence (text), Owner (person), Leaned on by (text), Tested by (relation -> Epics), Changed on (date) |
| 3.6 | Ledger Metrics | metrics_db | Venture (relation -> Ventures), Phase (relation -> Phases), KPI id (text), Target (number), Value (number), Value text (text), Source (select: agent-observed, operator-reported), Observed via (text), Measured at (date), Reported by (person), Gate for (text) |
| 3.7 | Ledger Coaching Tracks | coaching_tracks_db | Slug (text), Mentee (person), Mentor (person), Observer (person), Mode (select: attached, standalone), attached_to (relation -> Ventures, two-way, shown on Ventures as "Coaching tracks"), Repo (url), Growth thesis (url), Rhythm (text), Status (select: discovery, active, paused, completed), Current phase (text), Graduated categories (number), Last graduation report (url) |
| 3.8 | Ledger Readouts | readouts_db | Venture (relation -> Ventures), Phase (relation -> Phases), Coaching track (relation -> Coaching Tracks), Readout (select: operator-check-in, pipeline, investor, phase-gate, coaching-check-in, observer, convene-prep), Audience (person), Due (date), Status (select: due, drafted, delivered, missed), File path (text), PR (url), Delivered on (date) |

After 3.2 exists, add the back-relation on Partners: `notion-update-data-source` on
`partners_db` adding `Epics` (relation -> Epics) and `Venture` (relation -> Ventures); and
on Intake add `Venture` (relation -> Ventures). After 3.7 exists, add to Epics:
`coaching_track` (relation -> Coaching Tracks, two-way, shown on Coaching Tracks as
`Epics`) and `references_epic` (relation -> Epics, self, one-way). Relations that need a
target created later are always added with `notion-update-data-source` after both sides
exist.

## Step 3b: The 2.0 databases (new 2.0 ventures, and ledger-migrate on 1.x ventures)

Never on an unmigrated `.bdlc` venture (plan amendment 48). Shapes and select options are
in `references/notion-schema.md`, "2.0 databases". Create in this order; add each
self-relation and cross-relation with `notion-update-data-source` once both sides exist.

| Order | Title | Config key | Relations added after creation |
|---|---|---|---|
| 3b.1 | Ledger Seats | seats_db | Venture; Reports to (self) |
| 3b.2 | Ledger Goals | goals_db | Venture; Parent (self); Owner seat (-> Seats); Depends on (self, two-way as Needed by); Epics (-> Epics); Phase (-> Phases) |
| 3b.3 | Ledger Milestones | milestones_db | Venture; On (-> Goals); Depends on (self, two-way as Needed by) |
| 3b.4 | Ledger Scenarios | scenarios_db | Venture |
| 3b.5 | Ledger Decision Types | decision_types_db | Venture |
| 3b.6 | Ledger Helpers | helpers_db | Venture |
| 3b.7 | Ledger Agent Log | agent_log_db | Venture; Helper (-> Helpers) |

Then seed:
1. Seats: the root seat (the venture) held by the operators; one seat per other person in
   config `## People` with their roles, reporting to the root (mentor and investor seats
   exist on a solo venture too; they do not make it multi-operator).
2. Decision Types: the default tier rows (`references/dci.md`), silently for solo; a
   multi-operator venture also gets the named types of `templates/canon/dci.md` with a blank
   Decider, filled at the first convene.
3. Helpers: the day-one rows (Status active, or planned when the person did not turn
   them on), the Watchdog row (Status active; the watchdog logs as it), the Claude (live sessions) row (Status active; every skill run in a session logs as it), and for a
   multi-operator venture the backlog rows (Status planned), from `references/helpers.md`.
   Tasks `Source` must include watchdog, helper and convene (`references/notion-schema.md`).
4. Scenarios: Base only; Up and Down are written by ledger-scenarios.

Views: "My Ledger", "Needs my review", "At risk", "Register" (`references/notion-schema.md`,
"2.0 views").

## Step 4: Views (optional but recommended)

`notion-create-view` on Epics: "Board by State" (board, group by State, filter Venture =
current); "Needs human" (table, filter Needs human = true); "Waiting external" (table,
filter State = waiting-external, sort Time-box end asc). On Readouts: "Overdue" (table,
filter Status in due/drafted and Due < today). On Coaching Tracks: "By mentee" (table,
group by Mentee). On Epics: "Coaching epics" (table, filter coaching_track is not empty,
group by coaching_track). Views are per-venture-filtered by the venture's relation, never
by separate databases.

## Step 5: Register this venture

1. `notion-create-pages` in `ventures_db`: Name = venture name, Slug = `venture_slug`,
   Repo, Route, Operator/Mentor/Investor (resolve people via `notion-get-users` by email
   from the People lines; unresolvable -> leave blank and say so), Status = discovery,
   Config path = `.ledger/config.md`, kind = `kind:` from config (default business), stage = hobby (ledger-discovery sets Hypothesis once a thesis and a proof point exist). Record `venture_page_id`.
2. Write every id into `.ledger/config.md` (the Notion section) and commit.
3. Verify: `notion-fetch` each id once more; `notion-query-data-sources` on Epics with
   filter Venture = `venture_page_id` returns zero rows without error. Report one line per
   database: name, id, created-or-adopted.
4. Tell the owner (once, never auto-do it): "If you keep a Ventures database in Recall,
   add one link there to {{venture page url}}. Ledger never writes into Recall."

## Failure handling

- Notion unreachable (the connector absent in connector mode, or the bridge env var
  unset or the bridge server not answering in bridge mode): stop; the venture degrades to
  repo-only with a LOUD warning in `.ledger/config.md` (`ledger_page_id: NOT-CONNECTED`) and
  every skill repeats it.
- A create fails mid-way: re-run from Step 0; the probe adopts what exists.
- Schema drift (a property missing on an adopted database): `notion-update-data-source`
  adds it; never rename or delete an existing property - humans may have views on it.
  0.12.0 gate properties on an older database (Tasks Kind, Gate type, Phrase, Requested by,
  Gate since, Answered, Snoozed until, Chase count, Blocked by, Phase, Decision, Points to,
  Notes, the `dropped` option; Epics Blocked by; Ventures Watchdog heartbeat and note;
  Decisions Category): ledger-setup item 16 adds them, idempotently, GET first and PATCH only
  what is absent, and backfills existing Tasks rows with Kind = action.
