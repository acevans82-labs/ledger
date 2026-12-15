# KPIs: {{venture_name}}

<!-- docs/canon/kpis.md. Checklist section 10 and brief principle 3 (agents score, humans
report). Each metric names its SOURCE: `agent-observed` (the agent can compute it from a
connected system or a file) or `operator-reported` (a human states it; the agent never
fills it). Mirrored to the Notion Metrics database; readouts read from there. -->

- Status: {{draft | sparred | locked}}
- Proposed by: {{operator | agent-proposed from economics.md and market.md}}

## The five numbers that say the business is working

| # | Metric | Target | By when | Source | Observed via | Read cadence | Gate for |
|---|---|---|---|---|---|---|---|
| K1 | {{e.g. referral-sourced placements}} | {{n}} | {{date}} | agent-observed | {{pipedrive stage "placed"}} | weekly | Phase 0 |
| K2 | {{e.g. signed referral partners}} | {{n}} | {{date}} | agent-observed | {{pipedrive pipeline {{id}}}} | weekly | Phase 0 |
| K3 | {{e.g. occupancy}} | {{%}} | {{date}} | operator-reported | - | weekly | Phase 1 |
| K4 | {{e.g. monthly burn vs budget}} | {{<= budget}} | monthly | agent-observed | {{quickbooks + config operator_rate}} | monthly | every phase |
| K5 | {{e.g. partner satisfaction / anecdote}} | {{...}} | {{...}} | operator-reported | - | monthly | - |

<!-- Rules:
- A metric is agent-observed ONLY if the connector in .ledger/config.md is `on` and the
  query is written below. Otherwise it is operator-reported, whatever the intent.
- A target without a date is not a target.
- Every phase gate metric in phase-plan.md must appear here. -->

## Observation queries (agent-observed metrics only)

- K1: {{connector}} - {{the exact query / filter the agent runs}}
- K2: {{...}}
- K4: {{...}}

## Reporting prompts (operator-reported metrics only)

<!-- The readout asks the operator these, verbatim. -->

- K3: "{{operator}}, what was occupancy this week, and how do you know?"
- K5: "{{...}}"

## Leading indicators (optional)

| Metric | Predicts | Source |
|---|---|---|
| {{e.g. partner conversations held}} | K2 | operator-reported |

## Assumptions this doc leans on

- {{A-nn}} - {{claim}}
