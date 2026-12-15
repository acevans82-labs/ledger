# Phase {{N}} PRD: {{phase_name}} - {{venture_name}}

<!-- docs/phase-N/prd-phase-N.md. Written by ledger-discovery (Phase 0) or ledger-scoping
(N > 0). Locked after the critic APPROVEs; epics are scoped against the LOCKED version.
Every criterion is tagged AUTOMATED (agent-observable) or REPORTED (operator reports,
mentor reads). Critic passes append at the bottom. -->

- Status: {{draft | in-review | locked}}
- Phase state (Notion): {{scoped | active | gate-pending | closed}}
- Target end: {{date}} | Budget: {{amount}} funded by {{source}}
- Gate holders: {{mentor}} + {{investor}}
- Written by: {{skill}} with {{operator}} answering; driver: {{name}}

## Purpose

{{what this phase proves or builds, in two sentences, and which goal horizon it serves}}

## Gate metrics (from phase-plan.md; the phase advances on these, not on epic count)

| KPI | Target | Source | Current | Epics that move it |
|---|---|---|---|---|
| {{K1 ...}} | {{...}} | agent-observed | {{value or "not yet measured"}} | {{0.2, 0.4}} |
| {{K2 ...}} | {{...}} | operator-reported | {{...}} | {{...}} |

## Kill criteria for this phase

- {{kill if ... by ...}} (confirmed by {{investor}})

## Scope

### In scope

1. {{outcome}} - moves {{KPI}}
2. {{outcome}} - moves {{KPI}}

### Out of scope (refused on purpose)

- {{thing}} - because {{reason}}; revisit at {{phase}}

## Acceptance criteria for the phase

| # | Criterion | Tag | Observed via / reported by |
|---|---|---|---|
| P{{N}}-1 | {{text}} | AUTOMATED | {{connector + query}} |
| P{{N}}-2 | {{text}} | REPORTED | {{operator}}, read by {{mentor}} |
| P{{N}}-3 | {{text}} | AUTOMATED | {{file exists at path / site responds}} |

## Epic list (owners from raci.md; tiers from decision-rights.md)

| Epic | Title | Type | Owner | Tier | Target | Time-box | Gate contribution | Mode |
|---|---|---|---|---|---|---|---|---|
| {{N}}.1 | {{...}} | {{Build | Outreach | Research | Setup | Content | Finance/Legal}} | {{name}} | {{...}} | {{date}} | {{n weeks}} | {{KPI}} | {{operator-does/agent-coaches | agent-drafts/operator-approves}} |
| {{N}}.2 | {{...}} | {{...}} | {{...}} | {{...}} | {{...}} | {{...}} | {{...}} | {{...}} |

<!-- Parallelism: epics with different owners may run at once. Note dependencies below. -->

## Dependencies and critical path

- {{N}}.2 waits on {{N}}.1 because {{...}}
- External: {{wait}} ({{expected duration}}, A-nn)

## Money

- Budget by epic: {{N}}.1 {{amount}}, {{N}}.2 {{amount}}, reserve {{amount}}
- Expected operator hours: {{n}}/week x {{weeks}} x {{operator_rate}} = {{burn}}
- Who pays: {{...}} | If the phase fails: {{what is lost, who is made whole}}

## Assumptions this PRD leans on

- {{A-nn}} - {{claim}} ({{status}}) - {{tested by epic N.M | not tested this phase}}

<!-- A plan leaning on an unconfirmed assumption with no epic testing it is an
ESCALATE finding. -->

## What the operator learns this phase

- {{skill or judgment}} - through epic {{N.M}}

## Critic passes

<!-- `## Critic Pass N` headings append below; the count is the cycle counter. -->
