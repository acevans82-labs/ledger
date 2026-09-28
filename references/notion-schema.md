# Notion schema: the BDLC databases

Notion is BDLC's state store and the surface humans read. It plays the role Linear plays in
NDLC, widened: Linear in NDLC holds pointers and status; Notion in BDLC holds status AND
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
   state property; if a human changes one by hand, bdlc-doctor reports the drift and the
   session asks which is right.

A venture with no Notion connected runs repo-only: state lives in front-matter on the
repo files and every skill prints a loud warning that the human surface is missing.

## Isolation rule

Where these databases live is the information architecture's call
(`references/information-architecture.md`, houses not rooms): a shared venture's
databases live under the BDLC top-level page of the venture's OWN workspace; a solo
venture's live under the BDLC page of the owner's personal workspace. No BDLC database
lives inside the owner's other systems; Avery's Recall databases are never touched. Exactly
one inbound link exists: a URL property on the owner's Ventures record (in Recall or
wherever the owner tracks ventures) pointing at the venture's BDLC Ventures row. Nothing
links outward from BDLC. Every BDLC database carries a `Venture` relation so one BDLC
page can serve many ventures where several share a workspace (solo ventures).

## Databases

Property types use Notion's names: title, rich text, select, multi-select, status, date,
number, checkbox, url, person, relation, rollup, formula, created time, last edited time.

### Ventures

| Property | Type | Notes |
|---|---|---|
| Name | title | |
| Slug | rich text | Matches `.bdlc/config.md` and the repo name |
| Repo | url | GitHub URL of the venture repo |
| kind | select | business, mission. The vocabulary profile (brief section 4d; `references/kind-profiles.md`); written by bdlc-discovery before the route |
| Route | select | Fresh Idea, Existing Business, Takeover, Turnaround |
| Operator | person | |
| Mentor | person | |
| Investor | person | The third seat; labelled Funder in every human-facing turn when kind = mission |
| Current phase | relation -> Phases | Single |
| State | select | discovery, active, paused, closed |
| stage | select | hobby, Hypothesis, Proof, Repeatable, Scalable, Investable, Sustainable, Endowed. The maturity stage (business ladder ends Investable; mission ladder ends Sustainable with Endowed optional) (brief section 4b); written only by bdlc-closeout (promote / demote) and by bdlc-discovery when it lands the venture at Hypothesis |
| Stage earned at | relation -> Phases | The phase whose closeout set the current stage; blank at hobby |
| Budget (total) | number | Currency |
| Burn to date | rollup | Sum of Phases.Burn |
| Canon summary | rich text | Mirror of venture.md first section |
| Phases | relation -> Phases | |
| Coaching tracks | relation -> Coaching Tracks | Tracks attached to this venture |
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
| Burn | number | Operator hours x rate plus spend; written by bdlc-readout |
| Gate metrics | relation -> Metrics | The metrics this phase advances on |
| Kill criteria | rich text | Mirror from phase-plan.md, with date |
| earns_stage | select | Optional: Hypothesis, Proof, Repeatable, Scalable, Investable, none. The stage this phase promotes to when its gate passes; `none` is a hardening phase |
| Stage decision | select | promote, hold, demote. Written by bdlc-closeout with the gate decision |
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
| State | status | scoped, planned, in-review, approved, in-progress, waiting-external, accepted, parked, killed |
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
| Critic cycle | number | Count of `## Critic Pass N` headings; written by bdlc-critic |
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
| Name | title | |
| Venture | relation -> Ventures | |
| Epic | relation -> Epics | |
| Owner | person | |
| State | status | todo, doing, waiting-external, done, dropped |
| Due | date | |
| Source | select | plan, acceptance, pending-action, readout |
| Notes | rich text | |

Tasks are the tracked form of a pending action (the critic's untracked-pending-action check
accepts a Tasks row or an acceptance checklist item, nothing else).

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
| Category | select | From decision-rights categories |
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

A Metrics row with Source = agent-observed and Observed by = operator is a drift bdlc-doctor
reports; a row with Source = operator-reported and Observed by = agent is a bug.

### Readouts

| Property | Type | Notes |
|---|---|---|
| Name | title | "Investor readout, Sep 2026" |
| Venture | relation -> Ventures | |
| Phase | relation -> Phases | |
| Kind | select | operator-check-in, pipeline, investor, phase-gate |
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
| Slug | rich text | Matches `docs/tracks/<slug>/` and the `## Coaching tracks` line in `.bdlc/config.md` |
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
the person, and bdlc-reporting's per-mentee view is the only place they are shown together.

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
| Missed readouts | Readouts | State = missed or (State != delivered and Due < today), sorted by Days overdue | Everyone; bdlc-reporting reads it |
| Assumptions board | Assumptions | Board by Status | Mentor, before every critic spar |
| Time-box watch | Epics | Time-box expires within 7 days and State != accepted | Operator |
| Tracks by mentee | Coaching Tracks | Group by Mentee; shows Mode, attached_to, Status, Graduated categories | Mentor |
| Coaching epics | Epics | coaching_track is not empty; group by coaching_track; shows references_epic | Mentor and mentee |

bdlc-setup creates every database and view; bdlc-doctor verifies them by name and reports
any missing property or view as a fix-it item.
