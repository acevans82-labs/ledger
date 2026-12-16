---
name: ledger-scenarios
description: Scenario planning for a Ledger venture: named base, up and down cases (and any extra named case) over the money model and the bets, each with assumptions, observable triggers, effect on goals and a response, and a critic attack on each case. Builds the cases from canon (economics, investment or impact thesis, assumptions register, goal tree), writes docs/canon/scenarios.md and the Scenarios database, runs ledger-critic on each case, and marks a case fired when its trigger is observed. Use when the user says "scenario planning", "build the scenarios", "what is our down case", "base up and down", "stress the model with base, up and down cases" (named cases only), "add a scenario", "did a trigger fire", "we are living in the down case", or when the convene finds a fired trigger. Needs a venture with canon; a new idea with no venture yet goes to ledger-discovery. A bare request to pressure-test the model or check one number, with no named cases, goes to ledger-validate.
---

# Ledger-Scenarios Skill

## Purpose

Plans fail along predictable lines. Naming them before they happen, with a trigger that says "we are now in this case" and a response agreed in advance, is what lets the convene move fast. Doctrine: `references/structure.md`, "Scenarios". Never cut (plan decision 4). Required for multi-operator ventures, offered to solo ones. On a 1.x layout (`references/layout.md`) the cases are written to `docs/canon/scenarios.md` only, with no database.

## Inputs

`docs/canon/economics.md`, the investment (or impact) thesis, `docs/canon/assumptions.md`, `docs/canon/goal-tree.md` (2.0) or `docs/canon/goals.md` (1.x), `.ledger/config.md`.

## Build or refresh the cases

Start from the rows onboarding already wrote (`references/journey.md` J1b: `first_scenarios:` in `docs/discovery/venture-config.md` and their Scenarios rows). Refine them; never ask the person to name them again.

1. **Base** is the plan of record. Copy its assumptions (each bet's metric value and each model input) by id, with the source of each number. No new numbers in base.
2. **Down.** Ask the operator(s): which two bets are most likely wrong, and how wrong? Default: the two bets with the weakest evidence in the assumptions register, each moved to its kill line. Every value cites an assumption id or is registered as a new unconfirmed assumption.
3. **Up.** Which bet could beat plan, and what would that let the venture do? One or two moves only.
4. **Triggers.** For every non-base case, at least one trigger that is observable, with a measure, a source and a date window ("fewer than 3 signed partners by March 31, from the CRM"). A trigger nobody can observe is rejected and rewritten.
5. **Effect on goals.** Which goals and milestones move, by how much; recompute the money model's runway and break-even for the case and state both.
6. **Response.** What the venture does in this case, decided now: cut, pause, raise, accelerate. Responses that need a flagged DCI decision name the decider.
7. Write `docs/canon/scenarios.md` (template `templates/canon/scenarios.md`) and the Scenarios rows (2.0). Commit and push.

## The critic attacks each case

Run ledger-critic once per case, the case as the document (`references/critic-ruleset.md`, "2.0 checks", scenarios). Record each verdict on the case. A REVISE loops on that case only. ESCALATE follows the critic's normal escalation path.

## A trigger fires

Set Fired on the case (2.0), log it with evidence (a person reporting it, or the scenario trigger watch when built), and create a convene agenda item: a Tasks row for every operator, Phrase `convene the ledger`. Deciding the venture is now living in the case is a goal change under DCI, taken at the convene, never here.
