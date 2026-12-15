---
name: ledger-acceptance
description: Accept a Ledger epic, per its type, with the operator in the session. Pulls the epic's plan and acceptance criteria; scores every AUTOMATED criterion itself by observing Notion, Pipedrive, QuickBooks, Calendar, or a live website through connectors or fetch and shows the evidence; asks the operator every REPORTED criterion one at a time with met / partly / not-yet buttons and captures their evidence in their words, never filling those in; runs the per-type walkthrough (Build: NDLC PR merged plus operator walkthrough; Outreach: pipeline numbers vs target plus operator report; Research: mentor reviews the document; Setup: walkthrough checklist; Content: artifact review plus metric; Finance/Legal: mentor plus investor sign-off); enforces the decision tier (the named approver must say yes for decide-with-review and escalate, logged in the decision log); fixes small document problems live under the scope guardrail, kicks structural problems back to planned or to replan, and handles an expired time-box with accept-as-done-enough. On "accept" it closes the epic in Notion, writes acceptance.md, updates metrics and the gate contribution, captures what the operator learned in one line, and names the next epic or readout. Use when the user says "accept epic N.M", "run acceptance for epic N.M", "acceptance for epic N.M", "let's close epic N.M", "is epic N.M done", "the epic is ready", "the outreach is done", or "the site is live, accept it".
---

# Ledger-Acceptance Skill

> **Layout first (2.0).** Read `references/layout.md` before anything else. On a 1.x venture (`.bdlc/config.md`, no `.ledger/`) read every `.ledger/` path in this skill as `.bdlc/` and `~/.claude/ledger/` as `~/.claude/bdlc/` when the former is absent, and run exactly the 0.12.0 behavior: no 2.0 database, no DCI regeneration, no forecast ladder, no vaults.

## Purpose

The gate where "worked on" becomes "done" (brief principle 4: done is not worked). The operator sits in the session and the epic is judged against the acceptance criteria its prompt locked, by type. The agent scores what it can observe and shows the evidence; the operator reports what only a person saw and the agent writes their words down unchanged (brief principle 3: agents score, humans report). The named approver for the epic's decision tier says yes or the epic does not close. And because the venture is a mentorship, the sitting ends by asking the operator what they learned, in one line, in their own words.

NDLC's acceptance boots a dev server and walks a human through UI judgments. This skill's "server" is the world: a CRM pipeline, a bank ledger, a calendar, a signed document, a partner who said yes on a phone call. Some of that is observable and some is not, and the whole design turns on never blurring the two.

## The six types at a glance (brief section 7)

| Type | The plan was | Agent scores (AUTOMATED) | Operator reports (REPORTED) | Who must say yes |
|---|---|---|---|---|
| Build | an NDLC brief | the PR merged; the site or sync live | the walkthrough felt right as a user | operator (+ tier approver) |
| Outreach | list, script, cadence, targets | CRM counts per stage vs target | what was actually said; which relationships are real | operator (+ tier approver) |
| Research | questions + sources | the document exists; each question has a section | nothing (the mentor reviews) | mentor |
| Setup | steps + checklist | the pipeline, template, folder, or process doc exists | a demonstrated run of the process | operator (+ tier approver) |
| Content | artifact + a metric | the artifact is published; the metric at its source | the operator's read of the response | operator (+ tier approver) |
| Finance/Legal | document + terms | the document exists; the terms match the plan | nothing (mentor and investor review) | mentor + investor |

"Tier approver" means the mentor at `decide-with-review` (the operator proposes, the mentor approves before it goes live) and mentor plus investor at `escalate`. At `decide-and-inform` the operator's own acceptance closes the epic.

## Trigger phrases

Trigger phrases are in the frontmatter description. Disambiguation: "accept the epic" with no number means the only epic in `in-progress` or `waiting-external` whose owner is the person in the session; if there are several, ask with buttons. A Build epic may also be triggered by the NDLC side finishing ("the PR merged") in that product's repo; acceptance still runs here, in the venture session.

Solo epics (ledger-solo: one epic outside a phase) go through this exact gate with their paths under `docs/solos/<slug>/` instead of `docs/phase-N/epic-M/`. A solo has no gate contribution step; everything else, including the tier check and the learning line, applies unchanged.

## Inputs

- `.ledger/config.md`: roles, Notion IDs, connectors present, the operator's rate.
- `docs/phase-N/epic-M/epic-prompt.md`: type, owner, tier, mode, target date, time-box, done-enough rule, gate contribution, learning line, and the acceptance criteria with their AUTOMATED / REPORTED tags and sources.
- `docs/phase-N/epic-M/plan.md` with its critic passes (the last VERDICT must be APPROVED) and any ASSUMPTION or PENDING ACTION blocks.
- `docs/phase-N/epic-M/deviations.md`, if it exists.
- `docs/phase-N/prd-phase-N.md` for the gate metrics this epic contributes to.
- `docs/governance/decision-rights.md` and `decision-log.md` for the tier check.
- The Notion Epic record and its related Metrics, Tasks, and Assumptions.

## Reconcile on claim

On claiming the venture, before any step below, read the Notion deltas since the last session of record: task states, epic states, dates, and operator notes that changed while no session was watching. Fold them into the working picture, and flag anything that looks like a replan trigger before doing this skill's own work: a gate metric that moved, a time-box that blew while nobody was looking, an epic killed by hand. Notion stays authoritative for state and the repo for content; there is no standing listener because sessions and routines are the only writers of record, and the watchdog covers the in-between (brief principle 11).

## Setup (before involving the operator)

1. **Find the epic and confirm it is acceptable.** Read the Notion Epic record; state must be `in-progress` or `waiting-external`. If it is `planned` or `in-review`, the plan has not passed the critic; say so and route to ledger-critic. If `in-review` with `Needs human` set (an open escalation-door gate for the mentor), say so and point at the mentor's inbox (`resolve the escalation on epic N.M`). Confirm the plan's last critic VERDICT is APPROVED; an epic executed against an unapproved plan is a finding in its own right (record it in `deviations.md`) and acceptance continues only if the mentor says so.
2. **Read everything in Inputs** and build the criteria list: number, text, tag, source.
3. **Check the time-box.** Compare today to the epic's target date and time-box. If the time-box has expired, note it now: the done-enough path (below) is in play for this sitting.
4. **Check the PENDING ACTIONS.** Every one the plan named must be closed (its Notion Task done, or its criterion met) or explicitly carried forward to a named epic. An open pending action with no home blocks acceptance.
5. **Identify the approver.** From the epic's tier: `decide-and-inform` means the operator's own acceptance closes it; `decide-with-review` means the mentor must say yes; `escalate` means mentor and investor both. Name the approver in the opening message; if they are not the person in the session, the closing step will wait on them, by opening an approve-epic gate for them through ledger-inbox rather than waiting in the session.
6. **Score every AUTOMATED criterion yourself, before the operator answers anything.** For each, go to its named source and observe: a Notion database query, the Pipedrive pipeline stage counts, a QuickBooks report, the Calendar search, a fetch of the live URL. Record the value observed, the source, and the timestamp, then score it met / partly / not yet against the criterion's target. If a source is unreachable (connector down, page 404), the criterion is NOT scored: it is marked `unobservable` with the reason, and the operator is told it will be re-scored when the source is back, or re-tagged REPORTED only if the mentor agrees that the agent genuinely cannot reach it. Never downgrade an AUTOMATED criterion to "the operator says it's fine" to get through the list.

   How to observe, per source (the evidence line always carries value, source, and timestamp):
   - **Notion:** query the named database with the filter the criterion states (for example Partners where stage = signed and venture = this one); the evidence is the count and the record titles.
   - **Pipedrive:** read the named pipeline's stage counts, or the deals moved since the epic started; the evidence is the count per stage and the deal names.
   - **QuickBooks:** pull the named report (P&L, invoices, payments) for the epic's date range; the evidence is the line value. Read only; this skill never creates an invoice or moves money.
   - **Calendar:** search the operator's calendar for the events the criterion names (partner meetings held, showings booked); the evidence is the event list with dates.
   - **Website or listing:** fetch the URL; the evidence is the status, the title, and the one element the criterion names (the booking form, the phone number, the listing price).
   - **Repo documents:** the file exists at the path the plan named and contains the sections the criterion names.

   If a criterion's source is not on this list and no connector reaches it, it was mis-tagged at scoping; score it `unobservable`, tell the operator, and note it for the mentor as a scoping finding.

   Every scored criterion, AUTOMATED or REPORTED, is recorded in `acceptance.md` in one fixed shape so ledger-reporting and ledger-closeout can read it without parsing prose:

   ```
   AC-{{n}} [{{AUTOMATED|REPORTED}}] {{criterion text}}
     score: {{met|partly|not yet|unobservable}}
     evidence: {{observed value at source, timestamp | operator's words, verbatim}}
     source: {{Notion db / Pipedrive pipeline / QuickBooks report / Calendar / URL / path | operator: name}}
     discrepancy: {{none | one line naming both values}}
   ```

## Opening message (the shape, filled with real values)

> Accepting epic {{N.M}}: {{name}} ({{type}}, owned by {{owner}}). It was for {{plain-English goal}} and it moves {{gate metric}} ({{what that metric means}}).
>
> What I could observe, I already scored:
> - {{criterion text}}: **met**. {{source}} shows {{value}} against a target of {{target}} ({{timestamp}}).
> - {{criterion text}}: **partly**. {{source}} shows {{value}}; the target was {{target}}.
>
> {{R}} criteria need your report, {{operator}}, about {{time feel}}. The approver for this epic is {{approver}} ({{tier}}, {{tier gist}}). Time-box: {{within, N days left / expired on date, done-enough rule in play}}.
>
> Say "ready" when you are.

## The walkthrough

1. **Open with the full picture.** The epic in plain English (type, owner, what it was for, which gate metric it moves); the AUTOMATED scores with their evidence, already done; the REPORTED criteria queued for the operator, count and rough time feel; the approver named; the time-box status. Every criterion carries its text (per `references/cite-and-define.md`, never a bare number); every term the operator may not know is defined per `references/plain-english.md`. Wait for "ready" or a button.
2. **REPORTED criteria, one at a time, with a progress marker** (`[2/5]`). For each: restate the criterion and what "met" means in plain language, then offer three buttons: **Met** / **Partly** / **Not yet**. Whatever they pick, ask for the evidence in one follow-up ("what did the contractor actually say?", "how many showings, and what happened at each?") and capture their answer verbatim as the evidence line. Never paraphrase it into something stronger, never fill it in from the AUTOMATED data, never suggest the answer. If the operator's report contradicts an agent-observed number (they say five partners signed, Pipedrive shows two in the signed stage), say so plainly and record both; the discrepancy goes in `acceptance.md` and the metric keeps the agent-observed value with the operator's report beside it.
3. **The per-type walkthrough,** after the criteria:
   - **Build.** Confirm the NDLC PR merged in that product's repo (read the PR state; a draft or open PR is not done, and Ledger never merges it). Then walk the operator through the result as a user would see it: the live site, the CRM-to-Notion sync firing, whatever the brief promised. Offer **Works as briefed** / **Something's off** per promised behaviour. Anything off is an NDLC bug and goes back to that repo as a solo; Ledger does not patch code.
   - **Outreach.** Pipeline numbers vs target (agent-observed, from the CRM: contacted, replied, met, signed) beside the operator's report of the conversations (REPORTED). Ask which relationships are real and which are a name on a list; record the operator's own count of "real" next to the CRM count.
   - **Research.** The mentor reviews the document against the questions the prompt listed: is each answered, with a source, and does the answer change an assumption in the register? Record the assumptions whose status changes (with evidence) and let the mentor confirm or refute them in `docs/canon/assumptions.md`. If the mentor is not present, the sitting's scores are saved as a draft and an approve-epic gate is created for the mentor; the epic stays in-progress.
   - **Setup.** Walk the checklist from the plan item by item with the operator; for each, observe it where the agent can (the pipeline stage exists in Pipedrive, the template is in the folder, the process doc is in Notion) and ask the operator to demonstrate the rest ("send a test lease from the template and tell me what happened").
   - **Content.** Review the artifact together (the listing, the page copy, the event plan) and score its metric at its source (views, enquiries, RSVPs). A beautiful artifact with no metric movement and no time left is a Partly, not a Met.
   - **Finance/Legal.** The document and its terms are read by the mentor and the investor; both must sign off (these epics are tier `escalate` unless `decision-rights.md` says otherwise). Record their sign-off in the decision log. Never accept on the operator's word alone. Absent signers each get their own approve-epic gate (one row per person); acceptance finishes when both are done.
4. **Prefer multiple choice.** Wherever a judgement is a pick (keep this wording, which partner to prioritise, whether "partly" is good enough to move on), present options with a recommendation first. Fatigue comes from ambiguity and rounds, not from item count.
5. **Close with the free-exploration nudge** (suggested, never required): "The criteria are done. If you have five minutes, tell me anything about this epic that no criterion asked about: what surprised you, what you'd do differently, what you noticed about the partner or the market." Anything raised is handled through the three-tier response below or recorded as a look-back note for closeout.

## When something's off: the three-tier response

**Tier 1: a small document problem, fix it live (the default).** A wrong date on the lease template, a missing column in the partner list, a Notion field that was never filled. Fix it in the epic's own documents and records, under the scope guardrail (this epic's documents and criteria only; nothing above the epic's tier), report it in one line, and continue. No re-review, no state change.

**Tier 2: a small related addition ("while we're here...").** Allowed, but logged, always: append what was added and why to `docs/phase-N/epic-M/deviations.md` before doing it. An unlogged extra is the one sin; closeout's look-back and the next epic's owner must know it exists.

**Tier 3: material expansion, especially into another epic's territory, or anything that commits money or a promise above the tier.** Refuse and name the line: "That is epic N.M+2's scope / that is a new epic / that spend needs the mentor under decide-with-review (the tier where the operator proposes and the mentor approves before it goes live). I can take it to ledger-replan or open a ledger-solo, but I will not do it here." The escape hatch is always replan or solo, never quiet doing.

## When it is structurally wrong

Not a tweak: a core criterion failed, the plan's approach turned out wrong, the partner said no and the whole epic rested on yes. Present both paths, recommend one, the operator (and approver) picks. An approver who is not the person in the session gets a tier-decision gate carrying both paths and the recommendation (ledger-inbox's create-gate helper, owner the approver, phrase `decide <task name>`); the epic stays `in-progress` until it is answered. The two paths:

1. **Kick back.** The plan needs another pass. Write what failed, what was expected, and what happened into `acceptance.md` as a failed sitting; set the epic to `planned` in Notion; the owner revises the plan; ledger-critic re-runs (the cycle continues from the file's existing passes). Flush every finding from this conversation into the repo before the sitting ends: a finding that lives only in the transcript dies with the thread.
2. **Replan.** The epic's premise was wrong, or its failure changes the phase: hand off to ledger-replan, which may park or kill this epic, re-scope its neighbours, and re-sync Notion. Set the epic to `parked` until replan rules.

### Re-running acceptance after a kick-back or a wait

When this skill is triggered again for an epic that has a draft `acceptance.md` from an earlier sitting (a kick-back, a `waiting-external` that landed, or a gate answered from the approver's own machine), read the draft first. Re-score every AUTOMATED criterion fresh (the world may have moved; a count from last week is not evidence today). For REPORTED criteria, show the operator their earlier answer and ask only whether it has changed; do not make them re-tell what they already told. Anything the kick-back named as failed is presented first, with what the revised plan (and its new critic pass) changed, so the operator judges the fix and not the whole epic again. The final `acceptance.md` keeps the earlier sitting's block above the new one; the history of how an epic got accepted is part of what the operator learns from.

## When the time-box has expired

If the time-box is past and the epic is not fully met, read the done-enough rule from the prompt aloud. If the done-enough rule IS met (the AUTOMATED scores and the operator's reports satisfy it), offer **Accept as done enough** (the approver's yes is still required; absent, an approve-epic gate whose Notes say "as done enough, gaps: ..."): the epic closes with every unmet criterion logged as a gap in `acceptance.md` and in the Notion record, the gap carried into the phase's closeout look-back, and any gap that still needs doing tracked as a Notion Task or a gap epic (ledger-scoping's mid-phase flow). If the done-enough rule is NOT met, the choices are kick back, replan, or park; "just close it" is not one of them. The point of a time-box is that waiting forever is itself a decision (brief principle 8: time is real), and the point of the done-enough rule is that the decision was made in advance, not under fatigue.

## When the epic is waiting on someone outside

If the sitting reveals that the epic cannot close because a third party has not acted (the bank has not opened the account, the permit office has not answered, the partner has not returned the signed agreement), this is not a failure and not a kick-back. Set the epic to `waiting-external` in Notion with three fields filled: who is being waited on, what exactly they owe, and the date by which waiting stops (from the epic's time-box, or a new date the operator names now). Save the sitting's scores so far as a draft `acceptance.md`. ledger-reporting surfaces every `waiting-external` epic with its stop date; when the external act lands, re-run this skill and it resumes from the saved draft rather than re-asking what was already reported. If the stop date passes with no movement, the time-box path below applies. This state is for third parties only; an absent mentor or investor is never a `waiting-external` party (0.12.0).

## The decision-tier check

Before "accept" can close the epic: if the tier is `decide-with-review`, the mentor must say yes in the session (a button) or, from their own machine, by answering the gate; if `escalate`, both the mentor and the investor. Record the approval in `docs/governance/decision-log.md`: what was accepted, the tier, who decided, the date, and one line of why. If the approver is not the person in the session, save the sitting as a draft acceptance.md, run ledger-inbox's create-gate helper (approve-epic; one row per approver at escalate; Notes: the ACCEPTANCE-LOG summary and the gaps; phrase `approve epic N.M`), commit and push, and stop; the epic STAYS `in-progress` with `Needs human` set. Nobody texts anybody: the watchdog chases the gate and the approver answers from their own machine. On the next claim, an answered gate carries the decision-log entry already written; continue at "Finishing" step 1 with that entry as the approver's decision (no second entry). The operator's own "accept" never substitutes for the approver's yes, however confident.

## Finishing: "accept"

When the operator says "accept" (or clicks it) and the approver has said yes, the steps below are one obligation: entering step 1 commits this sitting to delivering through the closing footer. If anything interrupts, handle it, then resume at the first undelivered step and say so in one line.

1. **Write `docs/phase-N/epic-M/acceptance.md`:** the sitting's start and end; every criterion with tag, score, evidence (observed value + source + timestamp, or the operator's verbatim report), and any discrepancy; the per-type walkthrough result; live fixes and logged additions; the done-enough gaps if any; the approver's decision with the decision-log reference; and the structured block:

   ```
   ACCEPTANCE-LOG: epic N.M ({{type}})
   session: {{ISO start}} -> {{ISO end}} ({{minutes}} min)
   criteria: {{T}} total = {{A}} automated / {{R}} reported
   automated: {{met}} met, {{partly}} partly, {{not}} not yet, {{u}} unobservable
   reported: {{met}} met, {{partly}} partly, {{not}} not yet
   discrepancies: {{d}}
   live fixes: {{t1}} (tier-1) + {{t2}} logged tier-2 additions
   time-box: {{within / expired, accepted as done enough with {{g}} gaps}}
   approver: {{name}} ({{tier}}), decision-log {{date}}
   operator learned: "{{one line, verbatim}}"
   ```

   Report it honestly: a Partly is a Partly, an unobservable source is unobservable, a declined exploration is logged as declined.
2. **Update the metrics.** Every Metric record this epic's criteria feed gets the observed value (source agent-observed) or the reported value (source operator-reported), dated. Never write an operator-reported number into an agent-observed metric, or the reverse.
3. **Record the gate contribution.** On the Phase record, the gate metric this epic moves gets its new value and a note naming this epic; if the epic moved it less than the PRD projected, say by how much, so closeout's look-back starts honest.
4. **Close the assumptions loop.** Any register entry this epic tested moves to `confirmed` or `refuted` with the evidence from the sitting, in the repo and in Notion; only the evidence gathered here justifies the move.
5. **Capture what the operator learned.** Ask once, plainly: "One line, in your words: what did you learn doing this?" Write it verbatim into `acceptance.md` and the Epic record. If the answer names a decision they now feel ready to make alone, flag it as a graduation candidate for closeout (brief section 4: the mentorship progress bar).
6. **Set the Epic to `accepted` in Notion** and read it back. Close the epic's Tasks. Never report the close on an unverified write. The approver's decision is a decision-log entry with its `Category:` line and a Decisions row (written by this step when the approver was present, or already written by ledger-inbox when they answered a gate; never both). Then commit and push with the commit-and-push block from `references/sync-discipline.md` (`git status --short`, read it; stage by name; commit; `git push origin main`; `git status -sb` clean): `acceptance.md`, the register, the log, and any live-fix files; the state flip and the push are one step (0.11.0).
7. **Name what is next.** Read the phase's Epic records: any epic whose `Blocked by` epics are now all accepted and whose owner is free moves to `in-progress` (or `planned` if it needs a plan pass) and the operator hears its first concrete action; if this was the last epic of the phase, say so and point at ledger-closeout; otherwise name the next readout from `operating-rhythm.md` and what the operator reports at it.
8. **End with the next-step footer** per `references/next-step.md`: the one action, last, in a copy-paste fence if it is a phrase (`accept epic N.M+1`, `close out phase N`, `draft the pipeline readout`).

## Final message to user

> Epic {{N.M}} accepted. {{A}} of {{T}} criteria met ({{partly}} partly, {{not}} not yet{{, accepted as done enough with the gaps logged}}). {{gate metric}} moved from {{old}} to {{new}} ({{PRD projected}}). Approved by {{approver}} under {{tier}} ({{gist}}); logged in the decision log. `acceptance.md` written; Notion updated.
>
> {{Operator}} learned: "{{verbatim line}}."
>
> {{Next epic: "Epic N.M+1 ({{name}}) is now in progress for {{owner}}: first action {{action}}, due {{date}}." / Last epic: "That was the last epic of Phase N; the gate is judged at closeout." / Otherwise: "Your next readout is the {{name}} on {{date}}; you will report {{what}}."}}
>
> **Next:** {{single action, footer form; a phrase in a fence if the operator will say it}}

## Hard rules

1. **Agents score, humans report, and the line is never blurred.** AUTOMATED criteria are observed by the agent with evidence shown; REPORTED criteria are answered by the operator and recorded verbatim. Never fill in a REPORTED criterion, never let an operator's word stand in for an AUTOMATED source, never re-tag to get through the list.
2. **Evidence on every line.** A score without an observed value and source, or a report without the operator's words, is incomplete.
3. **The approver's yes is not optional** at `decide-with-review` or `escalate`, and it is logged in the decision log every time. An absent approver is a gate task, not a relayed message.
4. **Build epics are accepted, never built or patched here.** The NDLC PR must be merged in its own repo; anything off goes back there as a solo.
5. **Every live fix stays inside the epic's documents and tier;** every Tier-2 addition is logged before it is made.
6. **Kick-backs flush the transcript first.** Every finding goes to `acceptance.md` or `deviations.md` before the state changes.
7. **Done-enough is a rule read from the prompt, not a mood.** An expired time-box with the rule unmet cannot be closed.
8. **Metrics keep their source.** Agent-observed and operator-reported values never overwrite each other.
9. **The learning line is the operator's words.** Never drafted for them, never skipped.
10. **No em-dashes.**
10a. **The accept step pushes** (`references/sync-discipline.md`). An acceptance file on one laptop is not an acceptance; `git add -A` only after `git status --short` was printed and read.
11. **Plain English and cite and define on every human-facing turn** (`references/plain-english.md`, `references/cite-and-define.md`): every criterion with its text, every tier and rule with its gist, every term the operator may not know defined, on every mention.
12. **The next-step footer on every human-facing turn** (`references/next-step.md`); button turns exempt.
13. **Verify every Notion write by reading it back.** The state string is what the rest of Ledger reads; an unverified `accepted` is an epic that silently never closed.
14. **Read only against the books and the CRM.** This skill observes QuickBooks, Pipedrive, and Calendar; it never creates an invoice, moves a deal, books an event, or moves money as a side effect of scoring.

## Outputs

- `docs/phase-N/epic-M/acceptance.md` with the ACCEPTANCE-LOG block
- `docs/phase-N/epic-M/deviations.md` updated with any Tier-2 additions
- `docs/governance/decision-log.md` entry for the approver's decision (tiers above decide-and-inform)
- `docs/canon/assumptions.md` entries moved on the sitting's evidence
- Notion: Epic `accepted` (or `planned` / `parked` / `waiting-external` on the other endings, or `in-progress` with an open approve-epic gate when the approver was absent), Metrics updated with sourced values, the Phase's gate metric and contribution note, Tasks closed, the learning line on the Epic record
- The next epic moved to `in-progress` or `planned`, or the closeout / readout named

## What this skill does NOT do

- Does not review plans. ledger-critic does, including the re-run after a kick-back.
- Does not replan, park, or kill epics on its own judgement. It proposes; ledger-replan and the approver decide.
- Does not close phases. ledger-closeout judges gate metrics and runs the look-back.
- Does not build or merge software. NDLC does, in the product's repo.
- Does not draft readouts. ledger-readout does; this skill only names the next one.
- Does not confirm assumptions without evidence gathered in the sitting, and never moves an entry the epic did not test.
