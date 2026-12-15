# Epic {{N}}.{{M}}: {{title}} - {{venture_name}}

<!-- docs/phase-N/epic-M/epic-prompt.md. The epic's contract. Written by ledger-discovery,
ledger-scoping, or ledger-solo against the LOCKED Phase PRD. The plan (plan.md) is written
against THIS file; the critic reviews plan.md against this file, the PRD, canon, and
assumptions.md. Every field in brief section 7 is here; none may be blank. -->

## Fields

- Type: {{Build | Outreach | Research | Setup | Content | Finance/Legal}}
- Owner: {{name}} (R/A for {{domain}} in raci.md)
- Decision tier: {{decide-and-inform | decide-with-review | escalate}}
- Target date: {{date}}
- Time-box: {{n}} {{days|weeks}} from start ({{start date}} -> {{end date}})
- Done-enough rule: {{the minimum result that closes this epic even if not everything landed}}
- Gate contribution: moves {{KPI id + name}} from {{current}} toward {{target}}
- Mode: {{operator-does/agent-coaches | agent-drafts/operator-approves}}
- State (Notion): {{scoped}} | Notion page: {{url}}
- Budget: {{amount}} | Expected operator hours: {{n}}
- Depends on: {{epic N.M | none}} | External waits: {{party, expected duration | none}}

## Goal

{{two or three sentences: the outcome, who it is for, and why it matters for the phase gate}}

## Acceptance criteria

<!-- Each tagged AUTOMATED (the agent observes it via a named connector, file, or URL) or
REPORTED (the operator reports it; the mentor reads it). An agent never writes a REPORTED
value. Source tags make ledger-acceptance's scored-vs-reported split mechanical. -->

| # | Criterion | Tag | Observed via / reported by |
|---|---|---|---|
| AC-1 | {{text}} | AUTOMATED | {{e.g. pipedrive: deals in stage "signed" >= 3}} |
| AC-2 | {{text}} | REPORTED | {{operator}}; mentor reads |
| AC-3 | {{text}} | AUTOMATED | {{e.g. file docs/.../x.md exists and has sections a, b, c}} |

## Plan expectations by type

<!-- Keep only the matching block. -->

- Build: the plan is an NDLC brief (see below); accepted on NDLC merge + operator walkthrough.
- Outreach: list, script, cadence, targets; accepted on pipeline metrics (AUTOMATED) + operator report.
- Research: questions + sources; accepted on a reviewed document (mentor).
- Setup: steps + checklist; accepted on a walkthrough checklist.
- Content: artifact + a metric; accepted on artifact review + the metric.
- Finance/Legal: document + terms; accepted on mentor + investor sign-off.

## What the operator learns here

{{the skill or judgment this epic builds, and how the agent coaches it: what the operator
does alone, what the agent drafts, what the mentor reviews}}

## Document and decision scope guardrail

- This epic may CREATE or EDIT only: {{paths, e.g. docs/phase-N/epic-M/*, docs/operations
  checklists named here}} and Notion rows it owns (its Epic, its Tasks, Partners it adds).
- It may NOT edit canon (`docs/canon/*`, `docs/governance/*`, `docs/phase-plan.md`, the
  locked PRD). A needed canon change is written to `deviations.md` and surfaced at
  acceptance for a closeout patch.
- Decisions inside this epic at tier {{tier}} or below are the owner's; anything above
  goes through the decision log and its tier's approver BEFORE acting.
- Spend above {{epic budget}} or outside {{categories}} is out of scope: stop and ask.
- Anything built, bought, promised, or signed beyond this prompt is logged in
  `deviations.md`, always.

## NDLC brief (Build type only)

- Product repo: {{slug}} -> {{owner/repo}} (config `product_repos`; ndlc_wired: {{yes|no}})
- NDLC entry: {{start discovery (new product) | run a solo (change to an existing one)}}
- Brief for NDLC: {{the product outcome in NDLC's terms - users, surfaces, the one thing
  that must work; NDLC writes its own PRD/plan/tests from this}}
- This epic moves to `waiting-external` when NDLC kicks off; accepted here on NDLC's
  merge (AUTOMATED: PR merged on {{repo}}) + operator walkthrough (REPORTED).
- Ledger does not touch that repo's branches, labels, or tests. Doctrine: the plugin's
  `references/ndlc-integration.md`.

## Assumptions this epic leans on or tests

- {{A-nn}} - {{claim}} ({{status}}) - {{tests it via AC-n | leans on it}}

## Kill / park rule for this epic

- Park if {{condition}}; kill if {{condition}} - decided by {{tier holder}}.
