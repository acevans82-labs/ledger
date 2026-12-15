---
name: ledger-closeout
description: The phase gate for a Ledger venture. Confirms every epic in the phase is accepted, parked, or killed; computes every gate metric against its target with its source (agent-observed or operator-reported); runs the kill-criteria check; drafts the investor brief via ledger-readout; runs the go/no-go with the three gates (operator, mentor, investor - buttons in session, one per person, recorded in the decision log at the escalate tier); runs the overrule docket (every overruled board finding whose revisit trigger has arrived comes back once for re-affirm or concede); drafts canon and governance patches for human review (canon is read-only otherwise); runs the decision-rights graduation review (what moves from decide-with-review to decide-and-inform); writes docs/phase-N/closeout.md; runs the look-back/look-forward that feeds the next phase's scoping; flips the Notion phase to closed and the next phase to scoped. Use when the user says "close out phase N", "phase gate", "run the gate for phase N", "finish phase N", "wrap up phase N", "phase N is done", "are we through the gate", "go/no-go on phase N", or when every epic in a phase has left the active states.
---

# Ledger-Closeout Skill

> **Layout first (2.0).** Read `references/layout.md` before anything else. On a 1.x venture (`.bdlc/config.md`, no `.ledger/`) read every `.ledger/` path in this skill as `.bdlc/` and `~/.claude/ledger/` as `~/.claude/bdlc/` when the former is absent, and run exactly the 0.12.0 behavior: no 2.0 database, no DCI regeneration, no forecast ladder, no vaults.

## Purpose

Run the phase gate. In NDLC, closeout is non-gating because a merged, hardened branch has already proved itself. In Ledger the phase gate IS the gate: principle 4 of the brief ("done is not worked") means a phase advances on gate metrics, decided by the people who hold the tier, not on the fact that everyone was busy. The investor funded a stage; this skill is where the stage is judged.

Three things happen here and nowhere else: the gate metrics are scored against targets with their sources exposed; the three humans each press their own button; and the decision-rights graduation is reviewed, which is the mentorship progress bar made visible. Around those, the familiar bookkeeping: canon patches drafted for review, a closeout document, and the look-back/look-forward that the next phase's ledger-scoping starts from.

## Trigger phrases

See the frontmatter. "Close out phase N" and its variants run the full flow. "Are we through the gate" / "gate status" runs Steps 1-3 and reports without asking for votes. A phase already `closed` in Notion gets a one-line "Phase N closed on DATE; summary at docs/phase-N/closeout.md" and stops.

## Inputs

- `docs/phase-plan.md` - gate metrics and targets for phase N, kill criteria and their deadlines, target dates, the outline of phase N+1.
- `docs/phase-N/prd-phase-N.md` - the locked PRD.
- Every `docs/phase-N/epic-M/` artifact: epic prompt, plan.md (with its `## Critic Pass N` history), acceptance.md, deviations.md.
- `docs/canon/*.md` - the canon set, especially `kpis.md`, `economics.md`, `assumptions.md`, `investment-thesis.md`.
- `docs/governance/decision-rights.md`, `raci.md`, `operating-rhythm.md`, `decision-log.md`.
- `.ledger/config.md` - `kind:` (the ladder and the third seat's label come from `references/kind-profiles.md`: business ends Scalable -> Investable with the investor confirming; mission ends Scalable -> Sustainable, Endowed optional, with the funder confirming), people and roles by name, tiers, cycle cap, and the `## Coaching tracks` lines (attached tracks this closeout writes to).
- Notion via the Notion MCP connector: the Phases row, every Epics row in phase N, Metrics, Assumptions, Decisions, Readouts. Notion is ground truth for STATE; the repo is ground truth for CONTENT.
- QuickBooks and Pipedrive if connected (actuals for money and pipeline metrics); Calendar if connected (the gate meeting date).

## Reconcile on claim

On claiming the venture, before any step below, read the Notion deltas since the last session of record: task states, epic states, dates, and operator notes that changed while no session was watching. Fold them into the working picture, and flag anything that looks like a replan trigger before doing this skill's own work: a gate metric that moved, a time-box that blew while nobody was looking, an epic killed by hand. Notion stays authoritative for state and the repo for content; there is no standing listener because sessions and routines are the only writers of record, and the watchdog covers the in-between (brief principle 11).

## Process

### Step 1: Confirm phase state

1. Via Notion, list every epic in phase N with its state. Every epic must be in a terminal state: `accepted`, `parked`, or `killed`.
2. If any epic is still active (`scoped` through `waiting-external`): list them with owner, state, and days in state, and say "Phase N still has open epics. Accept, park, or kill each one first (ledger-acceptance to accept; ledger-replan to park or kill)." STOP. An epic in `waiting-external` past its time-box is a candidate for its done-enough rule; say so, but the call belongs to acceptance, not here.
3. Set the Notion phase to `gate-pending` if it is still `active`. Announce the date and, if Calendar is connected, the gate meeting.

### Step 2: Score the gate metrics

For each gate metric in `docs/phase-plan.md` for phase N:

1. Pull the current value from its declared source. `agent-observed` metrics come from Notion Metrics, Pipedrive, QuickBooks, or a direct check (a site is live, a document exists). `operator-reported` metrics come from the latest Metrics row the operator reported; if none is fresher than the last readout, ask the operator now, one question at a time, and record the answer with their name.
2. Compare to target: met / not met / partially met, with the number and the source on the same line.
3. Never upgrade a source. An operator-reported "three contractors agreed" is never presented as observed. If an agent-observed metric has no connector to observe it, say "cannot observe; operator reports" and treat it as reported.

Then the **kill-criteria check**: for each kill criterion in the phase plan (the result that says stop, and by when), state plainly whether it fired. A fired kill criterion does not auto-kill the venture; it forces the go/no-go to include "stop" as a named option with the criterion quoted.

Then **money**: spend vs the phase budget, burn (operator hours x rate from config, plus cash spend), runway remaining, and the investment thesis's payback claim for this phase against what happened. Sources on every number.

### Step 3: The investor brief

Invoke ledger-readout to draft the phase-gate readout and the investor brief (burn vs budget, KPIs vs gate metrics, decisions needing the investor, asks). The brief is the document the three humans look at for the go/no-go. Offer a ledger-critic spar on the brief before the gate ("spar the gate brief") - recommended when a kill criterion is near or the numbers are mostly operator-reported.

### Step 4: Go/no-go - three gates, three buttons

Present the scored metrics, the kill-criteria result, the money line, and the brief. Then ask each person for their call, by name and role, with buttons:

- **Operator ({{name}})**: GO / GO WITH CONDITIONS / NO-GO / STOP THE VENTURE
- **Mentor ({{name}})**: the same four
- **Investor ({{name}})**: the same four - the investor's button is the one that commits the next phase's capital

Rules for the vote:

1. Every gate is recorded even when one person holds two or three roles: a solo founder presses three buttons and reads the brief three times, as operator, as mentor, as investor. The skill addresses each role by name and records which role answered.
2. If a person is not in the session, record their vote as PENDING, create a gate-vote gate for them (ledger-inbox's create-gate helper; page body: the scored table, the kill-criteria line, the money line, the brief's path; phrase `cast my gate vote for phase N`), push the brief, and park closeout at this step. Their vote is their own act from their own machine (ledger-inbox writes "Phase N gate vote: <name>"); the operator never relays it. On the next claim with every voter's row done, continue here and write the consolidated entry citing them.
3. GO WITH CONDITIONS requires the conditions in writing; they become criteria in the next phase's PRD and are handed to ledger-scoping.
4. NO-GO means the phase does not close: the skill asks what must change, records it, and routes to ledger-replan (rescope this phase, extend its date, or change gate metrics at the investor's tier).
5. STOP THE VENTURE is recorded, the phase is closed with outcome `stopped`, and the skill writes the closeout document as a post-mortem. No look-forward.

Every vote lands in `docs/governance/decision-log.md` and the Notion Decisions database as one entry: "Phase N gate", tier `escalate`, who decided (all three), outcome, date, the metrics line that justified it.

### Step 4b: The stage decision (promote / hold / demote)

Right after the vote, the same gate holders decide the venture's maturity stage (brief section 4b; the ladder and each stage's "what must be true" are in `references/governance.md`, "Maturity stages"; the kind's ladder top is in `references/kind-profiles.md`: Investable for a business, Sustainable then optionally Endowed for a mission, and this skill never offers a rung from the other kind's ladder). State, in plain words: the stage the venture holds now and where it was earned; the stage this phase declared it earns (`earns_stage` from the phase plan and PRD, or `none`); and, line by line, the gate evidence from Step 2 against that stage's "what must be true" (for Proof: the repetition count and the share through the intended channel, with sources).

Then ask for one of three, with buttons:

- **PROMOTE** to the declared stage. Allowed only on a GO or GO WITH CONDITIONS whose conditions do not touch the stage's "what must be true", and only when every metric that covers it was met. Scalable and the ladder top (Investable; Sustainable and Endowed for a mission) additionally require the **investor's** (funder's) explicit button; the mentor's alone does not promote them.
- **HOLD** at the current stage. The default for a `none` phase, for a NO-GO, for GO WITH CONDITIONS where a condition is one of the stage's requirements, and for any gate that passed on the holders' judgement rather than on the metric that covers the stage.
- **DEMOTE** to a named lower stage. Required as an option when a kill criterion fired or a refuted assumption (Step 5's register delta) invalidates an earlier gate: the "repeat" that turned out to be two referrals from one friend moves Proof back to Hypothesis. The holders choose the rung; the evidence is quoted.

A gate holder who is not the person in the session gets a stage-decision gate (ledger-inbox's create-gate helper; owner the holder; Notes: the stage line, the evidence line by line, and the recommendation; phrase `decide the stage for phase N`), one row per absent holder, and this step resumes when every row is done. The investor's (funder's) own row is mandatory for Scalable and the ladder top; nobody presses it for them.

Record the decision in `docs/governance/decision-log.md` and Notion Decisions as its own entry ("Phase N stage decision", tier `escalate`, who decided, promote/hold/demote, from and to stage, the evidence line), write it to the closeout document's "Stage decision" section, and set Notion `Ventures.stage` (and `Stage earned at`) plus `Phases.Stage decision`. Read both back. A stage is never changed anywhere else in Ledger.

### Step 4c: The overrule docket

Overrules sunset; this step is where they resurface (owner ruling 2026-08-24, third
feedback sitting: never buried forever). An overrule is a human decision (mentor or
investor tier) to proceed despite a board member's standing finding, logged in
`docs/governance/decision-log.md` with a revisit trigger: the next phase closeout by
default, or an explicit date or metric condition ("when 3 months of occupancy data
exists").

1. Sweep the decision log for every overrule whose revisit trigger has arrived: the
   default trigger arrives at THIS closeout; a date trigger arrives when the date has
   passed; a metric trigger arrives when the condition reads true from its source
   (agent-observed where it can be, operator-reported otherwise, source stated).
2. Each arrived overrule comes back exactly once. The board member who owned the
   finding re-raises it IN VOICE, name plus seat on every mention ("Sterling
   (Skeptical Investor) says: I was overruled on the payback gate in June. Three months
   later the occupancy data says..."), with any new evidence from this phase's gate
   metrics, acceptance records, and the assumptions register. New evidence is quoted
   with its source; no new evidence is said plainly too.
3. The human who holds the tier answers, per overrule, with buttons (absent: one overrule-ruling gate per arrived overrule, owner the tier holder who overruled, created through ledger-inbox's create-gate helper with the re-raise and any new evidence in Notes, phrase `rule on the overrule D-nnn`; the docket resumes when every row is done):
   - **RE-AFFIRM**: the overrule stands, with a NEW revisit trigger (never "forever";
     default the next closeout), logged as a fresh decision-log entry citing the old one.
   - **CONCEDE**: the member was right. The finding reopens into the next phase's
     planning: it is handed to ledger-scoping as a named input (and to ledger-replan if it
     invalidates the roadmap), logged, and its assumption rows updated.
4. Write the docket's outcomes to the closeout document's "Overrule docket" section:
   each overrule, the member (name plus seat), the re-raise summary, the decision, the
   new trigger or the reopened destination. Overrules whose triggers have NOT arrived
   are listed in one line each as standing, with their triggers, so nothing is
   invisible.

An empty docket is stated as empty. This step never re-litigates an overrule whose
trigger has not arrived and never lets a member re-raise the same overrule twice in one
docket.

### Step 5: Canon and governance patches (human-reviewed)

Canon is read-only everywhere else in Ledger; here it is patched, surgically, with the human's click on each patch.

1. Read the PRD, every epic's plan, critic passes, acceptance record, and deviations log.
2. Identify drift: what the phase learned that canon does not yet say. Common kinds: a market claim in `market.md` contradicted by calls; an offer or price change in `offer.md`; unit economics in `economics.md` now measured rather than assumed; a regulatory fact in `legal-regulatory.md`; an assumption in `assumptions.md` that should flip to confirmed or refuted with its evidence; a thesis claim in `investment-thesis.md` that held or did not; a RACI row that turned out wrong in practice.
3. Draft each patch as a surgical diff: file, exact text added or changed, reasoning (which epic surfaced it). Current truth only; the history goes in the closeout doc.
4. Present each patch with Accept / Modify / Reject buttons. The mentor reviews canon patches; the investor reviews any patch to `investment-thesis.md` or to deal terms. A reviewer who is not the person in the session gets one canon-patch gate per patch (ledger-inbox's create-gate helper; Notes = the diff; phrase `review canon patch <n> for phase N`); accepted patches are applied at item 5 on resume.
5. Apply accepted patches and mirror assumption status changes to Notion Assumptions. Log the set under "Canon patches" in the closeout doc.

If nothing drifted, say so. Do not manufacture patches.

### Step 6: Decision-rights graduation review

Read `docs/governance/decision-rights.md` and every decision-log entry from phase N tagged `decide-with-review`. For each category of with-review decision the operator made this phase, ask the mentor, one at a time, in plain words: "Kira made N decisions about {{category}} this phase; you approved all of them without changes. Graduate this category to decide-and-inform?" Buttons: Graduate / Keep with review / Tighten to escalate. If the mentor is not the person in the session, each category is a graduation gate owned by the mentor (ledger-inbox's create-gate helper; Notes: the count line and the decision-log ids it rests on; phrase `rule on graduation for <category>`); the review resumes when every row is done.

Each graduation is a patch to `decision-rights.md` (Step 5's review rules apply; the mentor decides) and a decision-log entry at the mentor's tier. Report the progress bar: categories at each tier now vs at discovery, and what graduated this phase. This is the mentorship outcome made measurable; it is never skipped, even when the answer is "nothing graduates yet".

**Attached coaching tracks (brief section 4e).** When `.ledger/config.md` lists tracks attached to this venture, this review IS each track's headline metric. For every track whose mentee is the operator: write the graduation report to `docs/tracks/<slug>/graduation/YYYY-MM-DD.md` (what the mentee now decides alone, since when, the decision-log entries as evidence, regressions with reasons, the count line), update the track's `decision-rights.md` with the same patches, set Notion `Coaching Tracks.Graduated categories` and `Last graduation report`, and close the track's phase N (its coaching epics must already be terminal; a coaching epic still open is listed and the track's phase stays open while the venture's closes, flagged in the closeout doc). The track's `phase-N/closeout.md` is written by this step with the scored track goals and the graduation report; the venture's closeout doc links to it. Tracks never alter anything in this step's venture-side output.

### Step 7: Write the closeout document

Write `docs/phase-N/closeout.md`:

```
# Phase N Closeout

**Phase:** {{name}}   **Started:** {{date}}   **Gate:** {{date}}   **Outcome:** GO / GO WITH CONDITIONS / NO-GO / STOPPED

## Gate metrics
| Metric | Target | Actual | Source | Met |

## Kill criteria
- {{criterion}}: fired / did not fire

## Money
Budget, spend, burn, runway, payback vs thesis - with sources.

## Epics
- Epic N.M {{name}} ({{type}}, {{owner}}): accepted {{date}} / parked ({{why}}) / killed ({{why}})

## The vote
Operator / Mentor / Investor - each vote, conditions, date. Decision-log pointer.

## Stage decision
earns_stage declared / stage before / promote, hold, or demote / gate evidence for the stage's "what must be true" / confirmed by (investor's button for Scalable and Investable) / stage after. Decision-log pointer.

## Overrule docket
Each arrived overrule: the finding, the member (name plus seat), the in-voice re-raise, re-affirmed (new revisit trigger) or conceded (reopened into phase N+1 planning). Standing overrules listed with their triggers. "None" when empty.

## Canon and governance patches applied
## Decision-rights graduation
## What the operator learned (rolled up from every epic's "what the operator learns here")
## Open items carrying into Phase N+1 (each with its Notion pointer)
## Look-back / look-forward (Step 8)
```

### Step 8: Look-back / look-forward

Walk three questions with the operator and mentor, grounded in the artifacts:

1. **What materially changed in the world while running this phase?** Assumptions confirmed or refuted, partners who said yes or no, costs that differed, rules discovered.
2. **Do the goals still hold?** Reread `docs/canon/goals.md` by horizon and the investment thesis against what the phase measured. Name any goal weakened, strengthened, or obsolete.
3. **Do the remaining phases and their gate metrics still make sense, in content and order?** Phase N+1 epic by epic; later phases in outline.

Outcomes: "roadmap holds" with the sharpest learnings recorded, or a set of proposed changes handed to ledger-replan with the why (closeout never edits the roadmap itself). Conceded overrules from the docket (Step 4c) ride along as named inputs to the next phase's scoping. Either way the section is written into the closeout doc; it is a declared input to ledger-scoping for phase N+1.

### Step 9: Notion and handoff

1. Set the Notion phase N row to `closed` (or `stopped`), with the outcome, gate date, and closeout doc path.
2. Set phase N+1 to `scoped` if the roadmap holds or replan settled it; leave it untouched when NO-GO sent the phase back.
3. Mark the phase-gate Readouts row delivered with the audience and date.
3a. For each attached track: set the track's phase in Notion `Coaching Tracks.Current phase` to N+1 (or leave at N with the open-epic flag from Step 6), and keep `Status` active unless the mentor pressed END THE TRACK, which this skill offers per track as one button after the graduation report.
3b. Mirror every decision this closeout logged (the vote, the stage decision, each overrule docket ruling, each canon patch, each graduation) as a Decisions row with its `Category:`, then commit and push with the commit-and-push block from `references/sync-discipline.md` (`git status --short`, read it; stage by name; commit; `git push origin main`; `git status -sb` clean): the closeout document, the canon and governance patches, the log, and the track folders; the Notion writes and the push are one step (0.11.0). Canon patches that are pushed are the only canon patches the other machines will ever see.
4. **End on the successor (0.10.0; next-step form 4, doctrine in `references/thread-naming.md`).** Roadmap holds: spawn the scoping chip via `spawn_task` - `title` EXACTLY `{venture} · phase {N+1} scoping *` (the lifecycle baton moves with it), `cwd` = the venture checkout, `tldr` the imperative phrase, a lean prompt (the role claim, the birth title as a fact, the closeout doc path as the declared input, this thread's exact title as the predecessor whose archive to offer, "the predecessor owns your title - do not set one"); arm the repair pass; the footer points at the chip with **Start locally** in bold. The look-forward demanded changes: the replan phrase in a fence (replan is a helper and runs in place - no chip). The venture stopped: "Next: nothing" plus what, if anything, will ping the human.

## Hard rules

1. **The gate is real.** No phase closes without the three votes recorded. A missing person is PENDING, not assumed, and PENDING is a gate task in Notion, not a text message.
1a. **The stage moves only here, only on gate metrics.** Promote, hold, or demote is decided at Step 4b on the scored metrics, recorded in the decision log at `escalate`, and written to Notion `Ventures.stage`. Scalable and Investable need the investor's own button. No other skill writes the stage.
2. **Agents score, humans report.** Every metric on the gate table carries its source; sources are never upgraded; unobservable metrics are asked for, never estimated.
3. **Canon patches are human-reviewed and surgical.** Drafting is the skill's; accepting is the mentor's (investor for thesis and deal terms). Never rewrite a canon file.
4. **Gate metrics change only at the investor's tier**, and only through ledger-replan. This skill reports them as written.
5. **Graduation review is mandatory**, even when nothing graduates, and it writes to every attached coaching track.
5a. **The overrule docket is mandatory**, even when empty. Every arrived revisit trigger is heard once, in the member's voice; every re-affirm carries a new trigger; every concession reopens the finding into the next phase's planning. No overrule is ever buried by silence.
6. **Look-back/look-forward is mandatory**, even when the roadmap holds. Roadmap edits go through ledger-replan only.
7. **Notion is written by the session, never hand-edited.** State flips and pointers here; content in the repo. No Notion: repo-only with a loud warning. The vote still happens in a Ledger session: each voter's own, on any machine, through the gate-vote gate when they are not in the closeout session; a vote relayed by the operator is not a vote (repo-only mode excepted, with its loud warning).
8. **Plain English.** Gate metric, kill criterion, burn, runway, tier, graduation: defined from `references/plain-english.md` on first use and whenever asked.
9. **No em-dashes.**
9a. **Step 9 pushes before the handoff chip is spawned** (`references/sync-discipline.md`). The scoping thread on any machine reads the closeout from origin; `git add -A` only after `git status --short` was printed and read.
10. **The next-step footer (every skill, every turn).** Per `references/next-step.md` (plugin root): End every human-facing turn with the single next human action as the absolute last content; "Next: nothing" plus what will ping them when idle is correct. Turns ending in buttons are exempt.
11. **Cite and define (every skill, every human-facing turn).** Never a bare Notion row ID, epic number, metric name, criterion number, or rule name in prose for the human: link plus one-clause identity for every epic, target plus source for every metric, briefest gist for every rule - on every mention. Full doctrine: `references/cite-and-define.md` (plugin root).

## Outputs

- Scored gate-metric table with sources; kill-criteria result; money line
- Phase-gate readout and investor brief via ledger-readout (`docs/readouts/`)
- Three recorded votes in `docs/governance/decision-log.md` and Notion Decisions
- The stage decision (promote / hold / demote) in the decision log, the closeout doc, and Notion `Ventures.stage`
- The overrule docket outcomes in the decision log and the closeout doc (re-affirms with new triggers; concessions handed to ledger-scoping or ledger-replan)
- Accepted canon and governance patches, with assumption status mirrored to Notion
- `docs/governance/decision-rights.md` graduation patches and the progress bar
- For each attached coaching track: `docs/tracks/<slug>/graduation/YYYY-MM-DD.md`, `docs/tracks/<slug>/phase-N/closeout.md`, and the Coaching Tracks row updated
- `docs/phase-N/closeout.md` including the look-back/look-forward
- Notion: phase N `closed` or `stopped`; phase N+1 `scoped` when decided
- (If applicable) a change list handed to ledger-replan

## What this skill does NOT do

- Does not accept, park, or kill epics (ledger-acceptance accepts; ledger-replan parks and kills).
- Does not scope the next phase (ledger-scoping, starting from this skill's look-forward).
- Does not edit the roadmap, renumber, or change gate metrics (ledger-replan, with the investor's tier for metrics).
- Does not send the investor brief to anyone (the operator delivers; ledger-readout logs it).
- Does not run the critic itself (it offers a spar on the brief; ledger-critic runs it).
- Does not touch NDLC repos (a Build epic's software was accepted through NDLC before the epic reached `accepted`).
