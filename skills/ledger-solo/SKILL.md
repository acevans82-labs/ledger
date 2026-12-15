---
name: ledger-solo
description: Run a single Ledger epic outside a phase through the same gates a phase epic gets - a one-off deal, a quick setup task, a single research question, a piece of content, a small finance or legal document. Reads canon read-only, writes a mini-PRD, generates a typed epic prompt (Build, Outreach, Research, Setup, Content, Finance/Legal) with owner, tier, target date, time-box, done-enough rule, mode, and "what the operator learns here", runs a ledger-critic spar on the plan, creates the Notion epic with phase = none, hands acceptance to ledger-acceptance, and closes out with optional canon patches on "close out solo <slug>". Use when the user says "run a solo", "solo for Harbor Lane", "one-off epic", "quick task through the ledger", "quick task through bdlc", "one deal", "single research question", "just set up Pipedrive", "one-off outreach", "close out solo <slug>", or wants one epic outside a phase.
---

# Ledger-Solo Skill

> **Layout first (2.0).** Read `references/layout.md` before anything else. On a 1.x venture (`.bdlc/config.md`, no `.ledger/`) read every `.ledger/` path in this skill as `.bdlc/` and `~/.claude/ledger/` as `~/.claude/bdlc/` when the former is absent, and run exactly the 0.12.0 behavior: no 2.0 database, no DCI regeneration, no forecast ladder, no vaults.

## Purpose

Run one epic through Ledger's quality gates without standing up a phase. Collapses scoping and closeout into one skill for ventures that already have canon. The critic spar, the typed acceptance, and the Notion record are exactly what a phase epic gets; what is missing is the phase PRD, the gate metrics, and the phase gate. A solo contributes to no gate metric by definition; if it would, it belongs in a phase.

Use when:
- A single deal, partner, or lead that deserves a plan and a critic before the operator commits to it
- A setup task (a CRM, a lease template, a direct-bill process) nobody planned into a phase
- One research question whose answer the next phase needs before scoping
- One piece of content, one document, one filing

Do NOT use when:
- The venture has no canon (run ledger-discovery first)
- The work is two or more epics (ledger-scoping, as a phase or a mid-phase gap)
- The work needs a canon change before it makes sense (ledger-scoping allows canon patches during scoping; a solo does not)
- The work moves a gate metric (it is a phase epic; use ledger-scoping's gap flow)

## Trigger phrases

In the frontmatter. "Close out solo <slug>" jumps to Step 6. Everything else starts a new solo at Step 1.

## Inputs

- `docs/canon/*.md` (read-only), `docs/governance/decision-rights.md` and `raci.md` (owner and tier), `docs/phase-plan.md` (to check the solo is not secretly a phase epic)
- `.ledger/config.md` (people, tiers, cycle cap, default time-box, rate)
- Notion via the MCP connector: the Ventures row, Epics, Decisions, Assumptions

## Reconcile on claim

On claiming the venture, before any step below:

1. Pull first: `git pull --ff-only origin main` (`references/sync-discipline.md`).
2. Read the Notion deltas since the last session of record (task states, epic states, dates, and notes that changed while no session was watching) and fold them into the working picture.
3. A gate this skill opened (a Tasks row with Kind `gate`) that is now `done` with an `Answered` date means its step continues from where it stopped, with the recorded answer; `todo` means say so in one line and stop again; `dropped` means treat it as declined.
4. Flag anything that looks like a replan trigger before doing this skill's own work (design brief principle 11).

## Pre-flight

1. Canon present? If not: "This venture has no canon. Run ledger-discovery first." STOP.
2. Notion venture row present? If not: "No Notion venture found. Run ledger-setup, or continue repo-only with a warning." Offer both.
3. Run ledger-doctor quick mode. Do not proceed past Step 4 on a red doctor.
4. An active phase with open epics? Warn once: "Phase N is active with K open epics. A solo runs beside it and competes for the operator's hours. Confirm, or fold this into the phase as a gap epic." Wait.

## Process

### Step 1: Scoping interview

1. Read canon (read-only), the RACI, decision rights, and the most recent closeout for context.
2. Ask the operator to describe the work. Address questions to the operator by name even when the mentor is driving; record who answered. Focus:
   - What does this deliver, in one or two sentences?
   - Which epic type is it (Build, Outreach, Research, Setup, Content, Finance/Legal)? The type sets the plan shape and the acceptance lens per the brief's table.
   - Why is it not part of the next phase? (If it moves a gate metric, stop and route to ledger-scoping's gap flow.)
   - Owner from the RACI; decision tier from decision rights (and a spend estimate, which may change the tier).
   - Target date, time-box, and the done-enough rule (what counts as finished if the world does not cooperate).
   - Mode: `operator-does/agent-coaches` (default for skills the operator must own, like outreach calls) or `agent-drafts/operator-approves` (grunt work).
   - Acceptance criteria, numbered, each tagged AUTOMATED (the agent can observe it) or REPORTED (the operator reports it, the mentor reads it).
   - Money: what it costs, who pays, what happens if it fails.
   - What the operator learns here.
3. No question cap. If the work turns out to be two or more epics, say "this is phase-sized; ledger-scoping" and STOP.

### Step 2: Write the mini-PRD

Write `docs/solos/<slug>/prd-<slug>.md`:

```
# Solo: {{name}}
**Slug:** {{slug}}   **Type:** {{type}}   **Owner:** {{name}} ({{RACI domain}})
**Tier:** {{decide-and-inform | decide-with-review | escalate}}   **Approver:** {{name}}
**Target:** {{date}}   **Time-box:** {{days}}   **Mode:** {{mode}}
**Canon snapshot:** read-only, no patches during scoping

## Summary
## Acceptance criteria (each AUTOMATED or REPORTED)
## Done-enough rule
## Money (cost, who pays, if it fails)
## Dependencies and external waits
## Assumptions this leans on (each with its status in docs/canon/assumptions.md)
## What the operator learns here
## Out of scope
```

### Step 3: Generate the typed epic prompt and self-check

Write `docs/solos/<slug>/epic-prompt.md` with the same rigor as ledger-scoping's epic prompts:

- **Reading list**: the mini-PRD, the canon files this type needs (Outreach: `market.md`, `offer.md`; Setup: `operations.md`; Finance/Legal: `legal-regulatory.md`, `investment-thesis.md`; Research: `assumptions.md`; Content: `offer.md`, `market.md`; Build: everything the NDLC brief needs per `references/ndlc-integration.md`).
- **Goal**, **type**, **owner**, **tier**, **target date**, **time-box**, **done-enough rule**, **mode**, **what the operator learns here** - verbatim from the mini-PRD.
- **Plan shape by type** (the brief's table): Build -> an NDLC brief; Outreach -> list, script, cadence, targets; Research -> questions and sources; Setup -> steps and checklist; Content -> artifact and the metric; Finance/Legal -> document and terms.
- **Acceptance criteria**, verbatim, each tagged AUTOMATED or REPORTED. A REPORTED criterion names who reports and who reads.
- **Open questions**, split: routine (any reasonable choice is fine), **ASSUMPTION FLAG** (a guess that would silently produce a wrong outcome - a price, a partner's willingness, a regulation), and **PENDING ACTION** (a task someone still has to do; it becomes a Notion Task or a checklist item, never a paragraph).
- **Plan file instructions**: the plan lives at `docs/solos/<slug>/plan.md`; ledger-critic appends `## Critic Pass N` headings to it; the count of those headings is the cycle count, capped per `.ledger/config.md`.
- **Scope guardrail**: the plan may only address the criteria above; anything else is logged to `docs/solos/<slug>/deviations.md` and routed to ledger-replan or a future epic.

Self-check against the mini-PRD: every criterion, dependency, money line, and learning objective present; no silent scope expansion; reading list includes the mini-PRD path. Fix and re-check before Step 4.

### Step 4: Notion epic and kickoff

1. Create the Notion Epics row: title, venture, **phase = none**, type, owner, tier, target date, time-box, state `scoped`, prompt path. State and pointers only; no prompt text in Notion.
2. Hand the plan to whoever the mode says writes it: `operator-does/agent-coaches` means the operator drafts `plan.md` with coaching questions from the session; `agent-drafts/operator-approves` means the session drafts it and the operator approves each section. Either way the plan lands at `docs/solos/<slug>/plan.md` and Notion flips to `planned`.
3. Spar: invoke ledger-critic on the plan (Notion `in-review`). APPROVED -> `approved`; REVISE -> revise and re-spar within the cap; ESCALATE or cap hit -> the mentor, by name, with the verdict written for a learner (the critic opens the escalation-door gate when the mentor is absent; this step resumes on its answer).
4. On approval, flip Notion to `in-progress`, confirm to the operator what they do next, and state the time-box date. Every state flip in steps 1 to 4 (`scoped`, `planned`, `in-review`, `approved`, `in-progress`) is followed in the same step by a commit and push of the mini-PRD, the prompt, and the plan with its passes (`references/sync-discipline.md`; 0.11.0). A Build solo hands its NDLC brief over now and sits in `waiting-external` on NDLC: a `spawn_task` chip wearing the DESTINATION's convention (`references/ndlc-integration.md`; title per NDLC's thread-naming for the route, `cwd` = the product repo's local checkout) when the person who will run it is present and the checkout exists on this machine, else the form-2 phrase (`start discovery` or `run a solo` in the product repo, addressed to the runner by name).

### Step 5: Acceptance (delegated to ledger-acceptance)

When the operator says the work is done (or the time-box lands and the done-enough rule applies), acceptance runs through ledger-acceptance with the solo's type lens: AUTOMATED criteria scored by the agent, REPORTED criteria walked with the operator one at a time, approver per tier (mentor for with-review, mentor and investor for escalate, and always mentor plus investor for Finance/Legal). "Accept" flips Notion to `accepted`.

### Step 6: Close out solo

Triggered by "close out solo <slug>" after acceptance.

1. Verify `accepted` in Notion. If not: "Closeout blocked; solo not yet accepted." STOP.
2. **Canon patch check.** Read the plan, critic passes, acceptance, deviations. Did this confirm or refute an assumption? Change a price, a partner fact, a regulation, a process? Draft surgical patches; present Accept / Modify / Reject per patch to the mentor (absent: one canon-patch gate per patch); apply the accepted ones; mirror assumption changes to Notion.
3. Write `docs/solos/<slug>/closeout-<slug>.md`: what was delivered, money spent vs estimate (with sources), canon patches, deviations, open items (each a Notion Task or a future epic), what the operator learned, notes for future scoping.
4. Decision-log entry if the solo included a decision at with-review or escalate tier, with its `Category:` line and a Decisions row.
4a. Then commit and push with the commit-and-push block from `references/sync-discipline.md` (`git status --short`, read it; stage by name; commit; `git push origin main`; `git status -sb` clean): the closeout file, the canon patches, the register, and the log; the Notion mirror and the push are one step (0.11.0).
5. Confirm to the operator and end with the footer. No successor; the venture's next work is whatever the operator starts next.

## Hard rules

1. **Canon is read-only during scoping (Steps 1-3).** If canon needs changing first, exit to ledger-scoping.
2. **Canon patches at closeout only**, human-reviewed, surgical.
3. **A solo moves no gate metric.** If it would, it is a phase epic.
4. **No question cap on scoping**; two-plus epics means ledger-scoping.
5. **Self-check the prompt.** Load-bearing; no shortcuts.
6. **Every criterion is AUTOMATED or REPORTED**, and the agent never scores a REPORTED one.
7. **One epic per trigger.**
8. **Notion is written by the session, never hand-edited**; state and pointers only. No Notion: repo-only with a loud warning.
9. **Build solos never build.** The NDLC brief is the deliverable; NDLC's own machinery does the rest in its own repo.
10. **Plain English.** Type, tier, time-box, done-enough, mode: defined from `references/plain-english.md` on first use and whenever asked.
11. **No em-dashes.**
11a. **Every state flip pushes** (`references/sync-discipline.md`). `git add -A` only after `git status --short` was printed and read.
12. **The next-step footer (every skill, every turn).** Per `references/next-step.md` (plugin root): The single next human action as the absolute last content; "Next: nothing" plus what will ping them when idle is correct. Turns ending in buttons are exempt.
13. **Cite and define (every skill, every human-facing turn).** Never a bare Notion row ID, epic number, criterion number, or rule name: link plus one-clause identity for every epic, text for every criterion, briefest gist for every rule - on every mention. Full doctrine: `references/cite-and-define.md` (plugin root).

## Directory structure

```
docs/solos/<slug>/
  prd-<slug>.md        mini-PRD
  epic-prompt.md       typed epic prompt
  plan.md              the plan; ledger-critic appends ## Critic Pass N
  acceptance.md        ledger-acceptance's record
  deviations.md        scope guardrail log
  closeout-<slug>.md   closeout summary
```

## Outputs

- `docs/solos/<slug>/` as above
- Notion Epics row with phase = none, state mirrored `scoped -> planned -> in-review -> approved -> in-progress -> (waiting-external) -> accepted`
- (If applicable) canon patches, assumption updates, a decision-log entry

## What this skill does NOT do

- Does not create canon (ledger-discovery) or scope phases (ledger-scoping).
- Does not run the critic itself (ledger-critic) or acceptance itself (ledger-acceptance).
- Does not build software (NDLC, in the product repo).
- Does not restructure the roadmap (ledger-replan) or close a phase (ledger-closeout).
- Does not report status (ledger-reporting) or draft readouts (ledger-readout).
