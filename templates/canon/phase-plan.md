# Phase plan: {{venture_name}}

<!-- docs/phase-plan.md. Brief sections 4 (kill criteria live here) and 5; checklist
section 11. Phases, gate metrics, kill criteria, target dates, critical path, external
waits, contingencies. Phases ADVANCE on gate metrics decided by the tier that holds the
phase gate (escalate: mentor + investor), never on "the epics are done". Mirrored to the
Notion Phases database. Renumbering is ledger-replan's job only. -->

- Status: {{draft | sparred | locked}}
- Phase gate holders: {{mentor}} + {{investor}} (tier escalate)
- Phase states: `scoped -> active -> gate-pending -> closed`

## Stage ladder

<!-- Brief section 4b. The maturity stage is a fixed vocabulary (hobby -> Hypothesis ->
Proof -> Repeatable -> Scalable -> Investable), decoupled from phase numbers. Only a
closeout moves it, only on gate metrics. Each phase below declares the stage it earns,
or `none` for a hardening phase. The investor tier confirms Scalable and Investable. -->

- Current stage: {{hobby | Hypothesis | Proof | Repeatable | Scalable | Investable}} (earned at {{discovery | phase N closeout}}, {{date}})
- Target per phase:

| Phase | earns_stage | The "what must be true" the gate metrics must cover |
|---|---|---|
| 0 | {{Proof}} | {{core transaction repeated by the operator through the intended channel: count + channel}} |
| 1 | {{Repeatable}} | {{playbook run by a non-founder; per-transaction economics positive}} |
| 2 | {{Scalable | none}} | {{...}} |

## Phases

| Phase | Name | Purpose (one line) | earns_stage | Target end | Budget | State |
|---|---|---|---|---|---|---|
| 0 | {{e.g. Proof point}} | {{produce the thesis proof point, repeated}} | {{Proof}} | {{date}} | {{amount}} | {{scoped}} |
| 1 | {{e.g. Repeat}} | {{...}} | {{Repeatable}} | {{date}} | {{...}} | {{scoped}} |
| 2 | {{...}} | {{...}} | {{Scalable | none}} | {{...}} | {{...}} | {{...}} |

## Gate metrics per phase

<!-- Each gate metric is a KPI from kpis.md (with its source) and traces to a goal in
goals.md. The gate PASSES when every metric meets target by the target date, or the
gate holders decide to advance anyway and log why (decision log, tier escalate). If the
phase earns a stage, these metrics together must cover that stage's "what must be true"
(the critic's Check 9 REVISEs a Proof phase with no repetition count or channel metric). -->

| Phase | Gate metric (KPI id) | Target | Source | Traces to goal |
|---|---|---|---|---|
| 0 | {{K1 referral-sourced placements}} | {{>= 1}} | agent-observed | {{90-day financial}} |
| 0 | {{K2 signed partners}} | {{>= 3}} | agent-observed | {{...}} |
| 1 | {{...}} | {{...}} | {{...}} | {{...}} |

## Kill criteria

<!-- The result that means STOP, and by when. Confirmed by the investor. Must agree with
investment-thesis.md "If Phase 0 fails". -->

| Phase | Kill if | By | Confirmed by |
|---|---|---|---|
| 0 | {{e.g. zero referral-sourced placements}} | {{day 120 / date}} | {{investor}} on {{date}} |
| 0 | {{e.g. city registration refused}} | {{date}} | {{...}} |
| 1 | {{...}} | {{...}} | {{...}} |

## Target dates and why

| Phase | Target end | External reason for the date | Defaulted by skill? |
|---|---|---|---|
| 0 | {{date}} | {{season, lease, investor deadline}} | {{no | yes - 90 days from kickoff}} |

## Critical path and external waits

| Wait | Waits on | Expected duration | Blocks | Status |
|---|---|---|---|---|
| {{e.g. entity formation}} | {{state filing}} | {{2-4 weeks, A-nn}} | {{epic 0.3}} | {{not started | waiting-external since {{date}}}} |

## Contingencies

| Bet | If it stalls | Plan B | Trigger |
|---|---|---|---|
| {{e.g. contractor referrals}} | {{no partner signed by {{date}}}} | {{adjuster channel first}} | {{date or metric}} |

<!-- "No contingency" is a valid entry; the critic will REVISE the Phase PRD for it. -->

## Assumptions this plan leans on

- {{A-nn}} - {{claim}}

## Critic passes

<!-- `## Critic Pass N` headings append below. -->
