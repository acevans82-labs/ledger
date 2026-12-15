# Notion schema: the Ledger databases

Notion is Ledger's state store and the surface humans read. It plays the role Linear plays in
NDLC, widened: Linear in NDLC holds pointers and status; Notion in Ledger holds status AND
human-readable mirrors of the repo's content, so the operator, mentor, and investor can read
without opening a repo.

## The two authority rules

1. **Repo markdown is authoritative content.** Canon, governance docs, PRDs, epic prompts,
   plans, critic passes, the decision log, the assumptions register all live in the venture
   repo under `docs/`. A Notion page that disagrees with the repo is stale; skills re-sync
   from the repo, never the reverse.
2. **Notion is authoritative state.** An epic's current state, a readout's delivered date,
   an assumption's status, a metric's latest value: these are read from Notion. Skills
   write state to Notion via the Notion MCP connector as they act. Nobody hand-edits a
   state property; if a human changes one by hand, ledger-doctor reports the drift and the
   session asks which is right.

A venture with no Notion connected runs repo-only: state lives in front-matter on the
repo files and every skill prints a loud warning that the human surface is missing.

## Isolation rule

Where these databases live is the information architecture's call
(`references/information-architecture.md`, houses not rooms): a shared venture's
databases live under the Ledger top-level page of the venture's OWN workspace; a solo
venture's live under the Ledger page of the owner's personal workspace. No Ledger database
lives inside the owner's other systems; Avery's Recall databases are never touched. Exactly
one inbound link exists: a URL property on the owner's Ventures record (in Recall or
wherever the owner tracks ventures) pointing at the venture's Ledger Ventures row. Nothing
links outward from Ledger. Every Ledger database carries a `Venture` relation so one Ledger
page can serve many ventures where several share a workspace (solo ventures).

## Databases

Property types use Notion's names: title, rich text, select, multi-select, status, date,
number, checkbox, url, person, relation, rollup, formula, created time, last edited time.

### Ventures

| Property | Type | Notes |
|---|---|---|
| Name | title | |
| Slug | rich text | Matches `.ledger/config.md` and the repo name |
| Repo | url | GitHub URL of the venture repo |
| kind | select | business, mission. The vocabulary profile (brief section 4d; `references/kind-profiles.md`); written by ledger-discovery before the route |
| Route | select | Fresh Idea, Existing Business, Takeover, Turnaround |
| Operator | person | |
| Mentor | person | |
| Investor | person | The third seat; labelled Funder in every human-facing turn when kind = mission |
| Current phase | relation -> Phases | Single |
| State | select | discovery, active, paused, closed |
| stage | select | hobby, Hypothesis, Proof, Repeatable, Scalable, Investable, Sustainable, Endowed. The maturity stage (business ladder ends Investable; mission ladder ends Sustainable with Endowed optional) (brief section 4b); written only by ledger-closeout (promote / demote) and by ledger-discovery when it lands the venture at Hypothesis |
| Stage earned at | relation -> Phases | The phase whose closeout set the current stage; blank at hobby |
| Budget (total) | number | Currency |
| Burn to date | rollup | Sum of Phases.Burn |
| Canon summary | rich text | Mirror of venture.md first section |
| Phases | relation -> Phases | |
| Coaching tracks | relation -> Coaching Tracks | Tracks attached to this venture |
| Watchdog heartbeat | date | 0.12.0; stamped by the ledger-watchdog routine on every run, before any analysis; ledger-doctor check 18 reads its age |
| Watchdog note | rich text | 0.12.0; the watchdog's one-line problem report (a missing comment capability, a missing token); empty when healthy |
| Kickoff date | date | |

### Phases

| Property | Type | Notes |
|---|---|---|
| Name | title | "Phase 0: First placement" |
| Venture | relation -> Ventures | |
| Number | number | |
| State | status | scoped, active, gate-pending, closed |
| Target date | date | |
| Budget | number | |
| Burn | number | Operator hours x rate plus spend; written by ledger-readout |
| Gate metrics | relation -> Metrics | The metrics this phase advances on |
| Kill criteria | rich text | Mirror from phase-plan.md, with date |
| earns_stage | select | Optional: Hypothesis, Proof, Repeatable, Scalable, Investable, none. The stage this phase promotes to when its gate passes; `none` is a hardening phase |
| Stage decision | select | promote, hold, demote. Written by ledger-closeout with the gate decision |
| Gate decision | relation -> Decisions | The escalate-tier entry that closed the phase |
| PRD | url | Repo path to prd-phase-N.md |
| Epics | relation -> Epics | |
| Readouts | relation -> Readouts | |
| Graduated categories | number | Written at closeout |

### Epics

| Property | Type | Notes |
|---|---|---|
| Name | title | "0.3 Contractor outreach" |
| Venture | relation -> Ventures | |
| Phase | relation -> Phases | Blank for a solo |
| Type | select | Build, Outreach, Research, Setup, Content, Finance/Legal |
| coaching_track | relation -> Coaching Tracks | Set when this is a coaching epic; blank for a venture epic. A coaching epic never counts toward the venture's epic list, burn, or gate metrics |
| references_epic | relation -> Epics (self) | Attached tracks only: the venture epic this coaching epic is a lens on. The venture epic is untouched |
| State | status | scoped, planned, in-review, approved, in-progress, waiting-external, accepted, parked, killed. There is no `escalated` state (0.12.0): a critic ESCALATE leaves the epic in-review, sets Needs human, writes Escalation reason, and opens an escalation-door gate for the mentor; the mentor's door moves it to planned or hands it to replan |
| Owner | person | From RACI |
| Tier | select | decide-and-inform, decide-with-review, escalate |
| Domain | select | Lead gen, Partner relationships, Property/product ops, Finance and books, Websites/tech, Legal, Investor relations |
| Mode | select | operator-does/agent-coaches, agent-drafts/operator-approves |
| Target date | date | |
| Time-box (days) | number | |
| Time-box expires | formula | In-progress date plus time-box |
| In-progress date | date | Set on entering in-progress |
| Done-enough rule | rich text | |
| Gate contribution | relation -> Metrics | |
| What the operator learns | rich text | |
| Waiting on | rich text | Party name; required in waiting-external |
| Chase date | date | Required in waiting-external |
| Blocked by | relation -> Epics (self) | 0.12.0; two-way, back-relation `Blocks`; written by scoping from the PRD's critical path and by replan's reconcile |
| Needs human | checkbox | DERIVED (0.12.0): true while any Tasks row with Kind = gate and Status todo or doing points at this epic; set and cleared by ledger-inbox's create-gate helper and answer flow, never by hand |
| Escalation reason | rich text | written by ledger-critic on ESCALATE |
| Critic cycle | number | Count of `## Critic Pass N` headings; written by ledger-critic |
| Last verdict | select | APPROVED, REVISE, ESCALATE |
| Prompt | url | Repo path |
| Plan | url | Repo path |
| NDLC handoff | url | Build only: the NDLC repo PR or Linear issue |
| Tasks | relation -> Tasks | |
| Decisions | relation -> Decisions | |
| Accepted date | date | |

### Tasks

| Property | Type | Notes |
|---|---|---|
| Name | title | Gate rows: `GATE: <gate type> · <target> · <owner>` (the idempotency key) |
| Venture | relation -> Ventures | |
| Epic | relation -> Epics | two-way (Epics.Tasks) |
| Phase | relation -> Phases | 0.12.0; two-way, shown on Phases as Tasks |
| Decision | relation -> Decisions | 0.12.0; the D-nnn row the answer wrote |
| Points to | url | 0.12.0; repo path of the document the gate is about when it has no epic or phase |
| Owner | person | the ONE person who owes the action; a gate with several approvers is one row per person |
| Requested by | person | 0.12.0; the person whose step is waiting (the person in the session that created the gate); the ladder escalates back to them |
| Status | select | todo, doing, waiting, done, dropped (the live name; the API cannot create status-typed properties, so this is a select) |
| Kind | select | 0.12.0: action (default; a pending action), gate (something a named person owes before a skill's step can finish) |
| Gate type | select | 0.12.0: approve-epic, escalation-door, gate-vote, stage-decision, overrule-ruling, canon-patch, graduation, confirm-answers, confirm-terms, tier-decision, other; blank when Kind = action |
| Phrase | rich text | 0.12.0; the exact phrase that answers the gate, as the doctor prints it (`approve epic 0.3`) |
| Blocked by | relation -> Tasks (self) | 0.12.0; two-way, back-relation `Blocks`; ledger-inbox computes who blocks whom across it |
| Due | date | |
| Gate since | date | 0.12.0; set at creation; T0 of the watchdog's ladder |
| Answered | date | 0.12.0; set when the answer lands |
| Snoozed until | date | 0.12.0; written by ledger-inbox's snooze phrase; the watchdog skips the row until then, and an expired snooze restarts the ladder |
| Chase count | number | 0.12.0; the watchdog's one Tasks write: the rung reached |
| Source | select | plan, acceptance, pending-action, readout, critic, closeout, discovery, replan, validate, coach, solo, scoping, inbox, and on 2.0 ventures watchdog, helper, convene (the skill or routine that created the row; ledger-migrate adds the three 2.0 options to a 1.x Tasks database) |
| Notes | rich text | what is owed, in two plain lines; after the answer, the answer verbatim with `answered by:` |

Tasks are the tracked form of a pending action (the critic's untracked-pending-action check
accepts a Tasks row or an acceptance checklist item, nothing else).

A Tasks row with Kind = gate is a GATE (0.12.0): something a named person owes the venture
before a skill's step can finish (an approval, a vote, a ruling, a confirmation). Gates are
created by the skill that needs the answer, at the moment it is owed, owned by the person
who owes it, chased by the watchdog on the escalation ladder (`references/alerts.md`), and
answered by that person with the row's Phrase from their own machine (skill ledger-inbox).
The epic stays in its working state while a gate is open; `waiting-external` is for third
parties only, never for an absent mentor or investor. Any number of people can hold gates
at once: the inbox and the doctor's `waiting on you` line are per person.

### Decisions

| Property | Type | Notes |
|---|---|---|
| ID | title | D-017 |
| Venture | relation -> Ventures | |
| Date | date | |
| Tier | select | decide-and-inform, decide-with-review, escalate |
| What | rich text | |
| Why | rich text | |
| Decided by | person (multi) | Two names required at escalate |
| Epic | relation -> Epics | |
| Phase | relation -> Phases | |
| Reversible | checkbox | |
| Category | select | From decision-rights categories, plus the gate categories epic-acceptance, escalation, phase-gate, stage, overrule, graduation, deal-terms, canon changes (0.12.0); the decision-log entry's `Category:` line must match one of these |
| Graduation event | checkbox | True when this entry records a with-review to decide-and-inform move |

### Assumptions

| Property | Type | Notes |
|---|---|---|
| ID | title | A-004 |
| Venture | relation -> Ventures | |
| Claim | rich text | |
| Status | select | unconfirmed, confirmed, refuted |
| Evidence | rich text | Needed, or found |
| Owner | person | |
| Leaned on by | multi-select | Canon doc names |
| Epics | relation -> Epics | Epics that test it |
| Updated | last edited time | |

### Metrics

| Property | Type | Notes |
|---|---|---|
| Name | title | "Referral partners signed" |
| Venture | relation -> Ventures | |
| Source | select | agent-observed, operator-reported |
| System | select | Pipedrive, QuickBooks, Calendar, Web, Repo, Notion, Operator |
| Current value | number | |
| Target | number | |
| Unit | rich text | |
| Cadence | select | weekly, monthly, per-gate |
| Last observed | date | |
| Observed by | select | agent, operator |
| Gate for | relation -> Phases | |
| Moved by | relation -> Epics | |
| History | rich text | Dated values, newest last |

A Metrics row with Source = agent-observed and Observed by = operator is a drift ledger-doctor
reports; a row with Source = operator-reported and Observed by = agent is a bug.

### Readouts

| Property | Type | Notes |
|---|---|---|
| Name | title | "Investor readout, Sep 2026" |
| Venture | relation -> Ventures | |
| Phase | relation -> Phases | |
| Kind | select | operator-check-in, pipeline, investor, phase-gate, coaching-check-in, observer, convene-prep (`convene-prep` 2.0.5, written by Convene prep). Ventures exist with either naming: `Kind` and `State` (drafted, delivered, missed; Harbor Lane, checked 2026-12-15) or, from later setups, `Readout` and `Status` (due, drafted, delivered, missed). A writer probes the database and uses whichever names it has, never adding a second property |
| Due | date | |
| State | status | drafted, delivered, missed |
| Delivered date | date | |
| Draft | url | Repo path |
| Presenter | person | |
| Audience | person (multi) | |
| Operator notes | rich text | The annotations |
| Days overdue | formula | Today minus Due when state != delivered |

### Partners/People

| Property | Type | Notes |
|---|---|---|
| Name | title | |
| Venture | relation -> Ventures | |
| Kind | select | contractor, adjuster, realtor, carrier, vendor, professional, other |
| Org | rich text | |
| Stage | select | mirror of the CRM stage if a CRM is connected |
| CRM id | rich text | |
| Owner | person | |
| Last touch | date | |
| Epics | relation -> Epics | |
| Notes | rich text | Operator-reported only |

This database is a mirror for ventures with no CRM and a pointer table for ventures with
one; the CRM is the system of record for pipeline counts when connected.

### Coaching Tracks

| Property | Type | Notes |
|---|---|---|
| Name | title | "Kira on Harbor Lane", "Mason, fall season" |
| Slug | rich text | Matches `docs/tracks/<slug>/` and the `## Coaching tracks` line in `.ledger/config.md` |
| Mentee | person | The operator seat |
| Mentor | person | |
| Observer | person | Standalone only, optional; holds no gate |
| Mode | select | attached, standalone |
| attached_to | relation -> Ventures | Required when Mode = attached; blank when standalone |
| Repo | url | The venture repo (attached) or the mentee's coaching repo (standalone) |
| Growth thesis | url | Repo path to `growth-thesis.md` (standalone); the venture's thesis path (attached) |
| Rhythm | rich text | "weekly check-in, Monday" or "folded into the venture operator check-in" |
| Status | select | discovery, active, paused, completed |
| Current phase | rich text | The track's phase name ("season", "Phase 0") |
| Epics | relation -> Epics | Coaching epics (the back-relation of `Epics.coaching_track`) |
| Readouts | relation -> Readouts | |
| Graduated categories | number | Written by the graduation report |
| Last graduation report | url | Repo path |
| Created | created time | |

Goals, decision rights, and the decision log live in the track's repo folder, never in Notion
page bodies. A person may appear as Mentee on several rows; nothing joins those rows except
the person, and ledger-reporting's per-mentee view is the only place they are shown together.

### Intake

| Property | Type | Notes |
|---|---|---|
| Name | title | Original file or doc name |
| Venture | relation -> Ventures | |
| Original location | url | |
| Classified as | select | canon, governance, research, contract, financial, archive, noise |
| Disposition | select | kept, merged, archived, dropped |
| Landed at | url | Repo path or Notion page |
| Pre-answered sections | multi-select | Checklist section names it pre-answered |

## 2.0 databases (migrated ventures only)

Created by ledger-setup on a new 2.0 venture and by ledger-migrate on a 1.x venture.
An unmigrated `.bdlc` venture never gets them (plan amendment 48). Doctrine:
`references/structure.md`, `references/dci.md`, `references/helpers.md`. All live under
the venture's Ledger page, beside the 1.x databases. Same probe-first, never-rename
rules as above.

### Seats

| Property | Type | Notes |
|---|---|---|
| Name | title | the seat, e.g. "Northfield sales" |
| Venture | relation -> Ventures | |
| Reports to | relation -> Seats (self) | blank at the root |
| Held by | person | one or more |
| Roles | multi-select | operator, mentor, investor, funder, plus custom |
| Scope | rich text | one sentence |
| Groups | multi-select | named lists (`references/vaults.md`); never a vault name |

### Goals

One database for goals, branch goals, bets and projects (Level tells them apart), so
roll-up is one self-relation.

| Property | Type | Notes |
|---|---|---|
| Name | title | |
| Venture | relation -> Ventures | |
| Level | select | goal, branch goal, bet, project |
| Parent | relation -> Goals (self) | the node this serves |
| Owner seat | relation -> Seats | exactly one |
| Owner | person | the seat holder accountable, denormalized for mentions and views |
| Horizon | select | 1 year, 3 years, 10 years (goals only) |
| Measure | rich text | |
| Claim | rich text | bets only |
| Metric | rich text | bets only |
| Kill line | rich text | bets only |
| Assumption id | rich text | bets only; the id in `docs/canon/assumptions.md` |
| Forecast | select | on track, at risk, miss (rolled up) |
| DCI override | rich text | "<decision type>: D <names>; C <names>; I <names>", one per line |
| Depends on | relation -> Goals (self) | back-relation Needed by |
| Epics | relation -> Epics | projects only |
| Phase | relation -> Phases | 1.x phases migrated as projects keep this link |
| Status | select | active, done, dropped, paused |
| Review | checkbox | a seeded or medium-confidence value waiting for a human (migration bets with no stated kill line, unresolved owners) |

### Milestones

| Property | Type | Notes |
|---|---|---|
| Name | title | |
| Venture | relation -> Ventures | |
| On | relation -> Goals | the goal or project |
| Owner | person | |
| Measure | rich text | a date, or a number by a date |
| Proof source | rich text | |
| Due | date | |
| Forecast | select | on track, at risk, miss |
| Forecast confidence | select | high, medium, low |
| Forecast evidence | rich text | |
| Forecast by | rich text | helper or person, and when |
| Ladder rung | number | 0 to 4; written only by the watchdog's forecast step |
| Ladder since | date | written only by the watchdog's forecast step |
| DCI override | rich text | same format as Goals; wins over the node it is On (`references/dci.md`, "DCI on any node") |
| Review | checkbox | medium-confidence write waiting for a human |
| Depends on | relation -> Milestones (self) | back-relation Needed by |
| Status | select | open, met, missed, re-dated, dropped |

### Scenarios

| Property | Type | Notes |
|---|---|---|
| Name | title | base, up, down, or a named case |
| Venture | relation -> Ventures | |
| Assumptions | rich text | values per bet and model input |
| Triggers | rich text | observable signals |
| Effect on goals | rich text | |
| Response | rich text | |
| Critic verdict | rich text | latest verdict and pass number |
| Fired | checkbox | set by a person or the scenario trigger watch (planned helper) |

### Decision types (the DCI table)

| Property | Type | Notes |
|---|---|---|
| Name | title | the decision type |
| Venture | relation -> Ventures | |
| Decider | person | one or more; all must agree |
| Consulted | person | |
| Informed | person | |
| Always needs approval | checkbox | |
| Spend max | number | budget rows only |
| Relocked | date | last convene that confirmed it |

### Helpers (the register)

| Property | Type | Notes |
|---|---|---|
| Name | title | |
| Venture | relation -> Ventures | |
| What it does | rich text | |
| Trigger | rich text | |
| Where it runs | select | venture, personal |
| Instructions live in | rich text | path |
| May write | rich text | allow-list, one database.field per line |
| Needs a yes for | rich text | |
| Status | select | planned, active, paused, retired |
| Built by | rich text | person or agent, and date |

### Agent log

| Property | Type | Notes |
|---|---|---|
| Entry | title | "<helper>: <action>, <row>" |
| Venture | relation -> Ventures | |
| Helper | relation -> Helpers | |
| Person | person | blank for venture helpers |
| Model | rich text | |
| Action | select | create, update, status, trash, restore, forecast, nudge, comment, text, warn, escalate, hold, undo, merge (`comment` 2.0.3) |
| Row | url | the row written |
| What changed | rich text | exact values |
| Evidence | rich text | excerpt verbatim, who, reason (`references/helpers.md`, "Evidence and citations"); "Review because:" first when medium, naming the runner-up candidate when there was one |
| Said by | rich text | who wrote or said the excerpt, with how sure (2.0.3) |
| Source link | url | opens the exact source, or the earlier Agent log row holding it (2.0.3) |
| Source id | rich text | meeting id, message id, discussion id, routine run; the dedupe key |
| Confidence | select | high, medium |

### 2.0 views

- **My Ledger** (Goals and Milestones, filtered Owner = me): what I own, sorted by Due,
  forecast colour.
- **Needs my review** (Milestones and Goals, Review checked, Owner = me).
- **At risk** (Milestones, Forecast in at risk or miss).
- **Register** (Helpers, grouped by Status).

## Counting rows: query the data source, never the relation array (0.11.0)

A relation property on a row (Ventures.Phases, Ventures.Assumptions, an Epic's Tasks)
returns at most 25 linked ids and sets `has_more: true` when there are more. It is a
preview, not a count. Every skill that needs "how many X does this venture have" or
"which X are linked" queries the X data source itself, filtered on its `Venture` relation
(or `Epic`, `Phase`) equal to the id in question, and follows `has_more` and
`next_cursor` until the last page. Harbor Lane's doctor reported "25 of 34 assumptions
linked" from the relation array when all 34 were; the rule exists so that never reads as
a finding again.

## Relations at a glance

```
Ventures 1 -> n Phases 1 -> n Epics 1 -> n Tasks
Tasks n -> n Tasks (Blocked by, self); Epics n -> n Epics (Blocked by, self); Tasks n -> 1 Phases, n -> 1 Decisions (0.12.0)
Epics n -> n Decisions, Assumptions, Metrics (gate contribution), Partners/People
Phases n -> n Metrics (gate metrics), 1 -> n Readouts, 1 -> 1 Decisions (gate decision)
Ventures 1 -> n Intake
Ventures 1 -> n Coaching Tracks (attached only; standalone rows have no Venture)
Coaching Tracks 1 -> n Epics (coaching_track); Epics n -> 1 Epics (references_epic, attached only)
Every venture-scoped database -> Ventures (the per-venture tag); Coaching Tracks -> Ventures only when attached
```

## Views

| View | Database | Filter and sort | Who reads it |
|---|---|---|---|
| Operator dashboard | Epics | Owner = operator, State in (approved, in-progress, waiting-external), sorted by Target date; group by State | Operator, daily |
| Mentor review queue | Epics plus Decisions | Epics with Last verdict = ESCALATE or State = in-review and Tier = with-review; Decisions at with-review with one name | Mentor |
| Investor view | Phases, Metrics, Readouts | Active phase; Metrics where Gate for = active phase; Readouts Kind = investor; Decisions at escalate | Investor, monthly |
| Waiting-external | Epics | State = waiting-external, sorted by Chase date; shows Waiting on | Operator and mentor |
| Missed readouts | Readouts | State = missed or (State != delivered and Due < today), sorted by Days overdue | Everyone; ledger-reporting reads it |
| Assumptions board | Assumptions | Board by Status | Mentor, before every critic spar |
| Time-box watch | Epics | Time-box expires within 7 days and State != accepted | Operator |
| Tracks by mentee | Coaching Tracks | Group by Mentee; shows Mode, attached_to, Status, Graduated categories | Mentor |
| Coaching epics | Epics | coaching_track is not empty; group by coaching_track; shows references_epic | Mentor and mentee |
| My inbox | Tasks | Kind = gate, Status in (todo, doing), group by Owner, sorted by Gate since; shows Gate type, Phrase, Requested by, Chase count | Everyone; ledger-doctor check 16 reads the same filter (0.12.0) |
| Blocked | Tasks and Epics | Blocked by is not empty, or an open gate points at the row; shows Owner and the blocker's owner | Operator and mentor (0.12.0) |

ledger-setup creates every database and view; ledger-doctor verifies them by name and reports
any missing property or view as a fix-it item.
