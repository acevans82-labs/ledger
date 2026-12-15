---
name: ledger-scoping
description: Scope a non-zero Phase of a Ledger venture (Phase 1, Phase 2, ...) and patch mid-phase gaps. Preflights ledger-doctor, reads the prior phase's closeout look-forward, canon, and the phase plan, runs a gap-closure interview with the operator, writes the Phase PRD (gate metrics with sources, kill criteria, budget, target dates, typed epics with owners from the RACI, decision tiers, time-boxes, done-enough rules, gate contributions, what-the-operator-learns, mode, and the dependency / critical path), generates and self-checks every epic prompt (Build epics produce an NDLC brief, never code), runs the consultation (the Board's pre-draft questioning; optional but the default, "run the consultation on phase N") before drafting and the mandatory ledger-critic board review on the PRD until APPROVED, syncs Phase, Epics, Metrics, and Assumptions to Notion, and kicks off the first epic(s). Use when the user says "plan phase N", "scope phase N", "start phase N", "set up phase N", "scope the next phase", "write the PRD for phase N", "create epics for phase N", or wants to define the work of an upcoming phase after the prior phase's closeout. Also trigger on "run the consultation on phase N" or "run the consultation on epic N.M" (the pre-draft Board consultation this skill hosts). Also handles mid-phase gaps: "add an epic to phase N", "we found a gap in phase N", "phase N is missing something", "patch phase N with a new epic", "we need one more epic before phase N is done". Phase 0 is ledger-discovery's job.
---

# Ledger-Scoping Skill

> **Layout first (2.0).** Read `references/layout.md` before anything else. On a 1.x venture (`.bdlc/config.md`, no `.ledger/`) read every `.ledger/` path in this skill as `.bdlc/` and `~/.claude/ledger/` as `~/.claude/bdlc/` when the former is absent, and run exactly the 0.12.0 behavior: no 2.0 database, no DCI regeneration, no forecast ladder, no vaults.

## Purpose

Scope one Phase (Phase 1 or higher) of a Ledger venture, end to end, in your interactive Claude Code session. The output is a phase PRD that has survived the critic, one prompt per epic that the operator (or the agent, per the epic's mode) can execute from cold, a Notion mirror the three humans can read from a phone, and the first epic(s) moving. Scoping is the last human-in step before work starts; the PRD interview, the prompt self-check, and the critic spar are the gates. There is no second "ready" stop sign: scoping ends by starting.

A business phase is not a software phase. Epics here are typed (Build, Outreach, Research, Setup, Content, Finance/Legal; brief section 7), owned by named people from the RACI, costed in dollars and operator hours, dated, time-boxed, and tagged with the decision tier that governs them. Several run in parallel because different people own them; the PRD states the dependencies and the critical path so parallelism is a plan and not an accident. And every epic carries "what the operator learns here," because the venture is also a mentorship (brief principle 7).

Phase 0 is ledger-discovery's job. This skill starts at Phase 1.

## Trigger phrases

Trigger phrases are in the frontmatter description. Two routes: the "scope phase N" family (and "scope the next phase", which infers the next unscoped phase from `docs/phase-plan.md`) runs full phase scoping; the gap family runs the Mid-Phase Gap flow at the end of this file. "Kick off epic N.M" for an already-scoped phase runs the Kickoff section by hand (the recovery path for an epic that was parked, waiting on an external, or blocked at scoping time).

## Inputs

- `.ledger/config.md`: the three people and their roles, cycle cap, Notion IDs, connectors present, operator hourly rate if not in `economics.md`.
- The canon set, `docs/canon/*.md`, especially `goals.md`, `economics.md`, `kpis.md`, `assumptions.md`.
- The governance docs, `docs/governance/*.md`, especially `raci.md` (owners; the doc is in the shape `decision_model` in `.ledger/config.md` picks, a DIC table by default or a full RACI, and any patch this skill makes keeps that shape) and `decision-rights.md` (tiers and spend thresholds).
- `docs/phase-plan.md`: the Phase N entry (gate metrics, kill criteria, target date, budget envelope).
- `docs/phase-(N-1)/closeout.md`: what the prior phase hit and missed, its look-forward, and what graduated.
- Every prior phase PRD, for what was built, signed, and learned.

## Reconcile on claim

On claiming the venture, before any step below, read the Notion deltas since the last session of record: task states, epic states, dates, and operator notes that changed while no session was watching. Fold them into the working picture, and flag anything that looks like a replan trigger before doing this skill's own work: a gate metric that moved, a time-box that blew while nobody was looking, an epic killed by hand. Notion stays authoritative for state and the repo for content; there is no standing listener because sessions and routines are the only writers of record, and the watchdog covers the in-between (brief principle 11).

## Process

0. **Doctor preflight.** Run ledger-doctor before reading or writing anything: the working directory is the venture repo (not a scratch folder), `.ledger/config.md` parses and names all three roles, the venture's Notion workspace (through the bridge or the connector, per `notion_mode`) and the Phases / Epics / Metrics / Assumptions / Tasks databases answer, and any optional connectors the phase will lean on (Pipedrive, QuickBooks, Calendar) are reachable. Writing a PRD to the wrong folder is silent and surfaces weeks later. A venture with no Notion degrades to repo-only with a loud warning in every turn of this session.

1. **Read the canon, config, and the Phase N entry** in `docs/phase-plan.md`. Note the gate metrics and their sources, the kill criteria, the budget envelope, the target date, and the stage the phase earns (`earns_stage` from the plan's stage ladder block, or `none`; brief section 4b). Read the venture's current stage from Notion `Ventures.stage` and say it in plain words in the first turn ("Harbor Lane is at Proof, earned at the Phase 0 closeout; this phase is planned to earn Repeatable"). If the phase plan has no Phase N entry, stop: that is ledger-replan's job (the phase plan is canon), not an improvisation here.

2. **Read the prior closeout's look-forward.** `docs/phase-(N-1)/closeout.md` names what the last phase deferred, what its gate metrics said about the assumptions, which decisions graduated to `decide-and-inform`, and what it recommends Phase N attack first. Treat its look-forward as the opening draft of this phase's epic list. Re-read `docs/canon/assumptions.md` with it: every assumption the prior phase refuted changes what this phase can lean on.

3. **Driver check, then the gap-closure interview with the operator.** Driver and operator may be different people (brief section 3: the mentor may drive while the operator answers). Ask once who is in the room; from then on address every question to the operator by name and record in the PRD's header who answered each section. **No question cap.** The interview locks, in this order so later answers build on earlier ones:
   - What the phase must prove (the gate metrics, restated by the operator in their own words; if they cannot, the metric is not understood and the PRD will say what it means per `references/plain-english.md`).
   - Which stage the phase earns, and whether the gate metrics cover that stage's "what must be true" (`references/governance.md`, "Maturity stages"). A Repeatable phase with no metric for "someone other than the founder ran the playbook" is not a Repeatable phase; either add the metric (at the investor's tier, via ledger-replan if the phase plan is locked) or set `earns_stage: none` and say so.
   - What the phase must NOT do (out of scope, named).
   - The money: the envelope from the phase plan, what is already committed, the operator's hours per week and rate, and who pays each line (investor tranche, revenue, operator).
   - The time: the target date, the external waits the operator already knows about (permits, partners' calendars, the bank), and the operator's own availability.
   - The candidate epics, one at a time, each typed (brief section 7) and each answering: what done looks like, who owns it (must be the domain's Decides name in dic mode, or Responsible or Accountable in raci mode, per `raci.md`; if nobody is, the roles doc has a hole and scoping stops until ledger-replan or a governance patch fills it), what it costs, when it is due, what it waits on, what makes it "done enough" when the time-box expires, which gate metric it moves, and what the operator learns doing it.
   - Prefer multiple choice with a recommendation over open questions wherever an answer is a pick, not a story.

4. **Chunk the epics.** An epic is the largest unit one owner can hold as one thread of work and one acceptance sitting. Split only on a named criterion: a genuine risk seam (an unconfirmed assumption the rest depends on, a partner's yes that gates everything after it), independently valuable increments (each epic pays off alone), high plan uncertainty (later work's shape depends on what earlier work reveals), or acceptance fatigue (the sitting would exceed one focused session). Different owners are a natural seam: work two people do in parallel is two epics. Present the chunking with one line of rationale per epic; the operator and mentor may collapse or combine at will; push back only on dependency or risk grounds, then defer and record it. The PRD carries a "Why these epics" section either way.

5. **Lock every epic's fields** (brief section 7), all mandatory:
   - Name, number (N.M), type (Build / Outreach / Research / Setup / Content / Finance/Legal)
   - Plain-English summary, 2-3 sentences for a teammate with no Ledger background
   - Owner (from the RACI) and the decision tier (`decide-and-inform`, `decide-with-review`, `escalate`) checked against `decision-rights.md`'s thresholds for the epic's spend
   - Cost: dollars plus operator hours x rate; budget line; who pays
   - Target date; time-box; done-enough rule
   - Dependencies (which epics must accept first) and external waits (who, expected turnaround)
   - Gate contribution: the phase metric this epic moves, and by how much if it succeeds
   - Acceptance criteria, numbered, each tagged AUTOMATED (the agent can observe it through a connector or a fetch) or REPORTED (the operator reports it, the mentor reads it). Never tag AUTOMATED what the agent cannot reach.
   - What the operator learns here: a named skill or judgement, not "learns about the business"
   - Mode: `operator-does/agent-coaches` (default for anything the operator must own: calls, negotiations, showings, partner relationships) or `agent-drafts/operator-approves` (grunt work: lists, first drafts, data entry, research compilation)
   - Kill or park trigger for this epic, and the contingency if it fails

6. **Dependency and critical path.** Lay the epics on a line with their dates and owners. State the critical path (the chain that, if any link slips, moves the gate date), the parallel tracks, and every external wait on the critical path. If one owner appears on two critical-path epics in the same week, say so and resolve it now. This is a required PRD section, not a diagram to admire.

7. **Assumptions sweep.** For each epic, list the assumptions it leans on. Every one must exist in `docs/canon/assumptions.md` with a status; add the missing ones as `unconfirmed` with the epic that will confirm or refute them. The critic's Check 2 (an unconfirmed assumption the plan leans on escalates) will read this register, so this sweep is what keeps the first spar from escalating on day one.

8. **Canon patches are allowed here.** If scoping reveals a needed change to the offer, pricing, a RACI owner, or a tier threshold, patch the canon or governance file directly and record the change in `docs/governance/decision-log.md` with its tier. Keep patches lean: current truth only, no history in canon; the reasoning lives in the PRD and the decision log. The critic's Check 1 (a canon change proposed inside a PRD escalates) exists to catch changes that were NOT made this way.

### Step 8b: The consultation (optional, but the default)

Before drafting the PRD, run THE CONSULTATION: the Board's pre-draft questioning phase
("run the consultation on phase N"; skipping is allowed but skipping is the exception,
and the skip is said out loud). The convening matrix (`references/critic-ruleset.md`,
"The Board") decides who attends; for a phase PRD that is June (Customer), Marge (CFO),
Sterling (Skeptical Investor), and Dee (Operator's Advocate), names per the `board:`
section of `.ledger/config.md`, written name plus seat on every mention.

Mechanics:

1. Each attending board member, in seat order, asks its questions colloquially, in
   voice: what it would need to believe before this phase's plan could survive its
   review. The humans (operator and driver, addressed by name) answer freestyle.
2. Rounds are unbounded. This is consult mode: non-binding, not cycle-capped, no
   verdict, no state change. Members may follow up on each other's ground, in seat
   order per round.
3. Each member closes with a **WATCHLIST** of 2 to 4 items, in voice: "You will get my
   official feedback when I see the plan; here is what I am still concerned about and
   will push on." Signed with the name.

Output: write `docs/phase-N/consultation.md` from `templates/canon/consultation.md`
(attendees, a summary of the exchange, the per-member watchlist), and copy the
watchlist section into the draft PRD's header when Step 9 writes it. The drafter must
address every watchlist item in the PRD or explicitly flag, in the header, why not.
Board review pass 1 then STARTS from the watchlist: each member checks its own items
first, then reads with new eyes; an item neither addressed nor flagged is a pass 1
finding.

The same step runs at epic scale ("run the consultation on epic N.M") before an epic
plan is drafted, with the epic-plan convening row deciding attendance and the output at
`docs/phase-N/epic-M/consultation.md`, watchlist copied into the plan's header.

9. **Write the Phase PRD** to `docs/phase-N/prd-phase-N.md`. Lead with the plain-English phase overview. Then: who answered; the consultation watchlist copied from `docs/phase-N/consultation.md` when Step 8b ran, each item marked addressed (where) or flagged (why not); the stage line (`earns_stage: {{stage | none}}`, the current stage, and the "what must be true" the gate metrics cover; mandatory, `none` is a valid answer); gate metrics with sources (agent-observed | operator-reported) and targets; kill criteria with the judgement date and who judges (the investor, per brief principle 5); budget, burn, runway after the phase; target dates; the epic table with every field from Step 5; the dependency and critical path section; the assumptions this phase tests; the readouts from `operating-rhythm.md` that fall inside the phase and their dates; out of scope; the graduation candidates (with-review decisions that could become decide-and-inform by closeout); "Why these epics."

### Step 10: Generate the epic prompt for EVERY epic

Write `docs/phase-N/epic-M/epic-prompt.md` for each epic. The audience is whoever executes the plan from cold: the operator for `operator-does` epics, the agent for `agent-drafts` epics, and always the critic. Include:

1. **Reading list.** Exact paths: the PRD, the canon files this epic leans on, `raci.md`, `decision-rights.md`, the assumptions this epic tests, the prior epic's `acceptance.md` if it is a dependency.
2. **Goal**, in plain English, and the gate metric it moves.
3. **Type, owner, tier, mode, cost, target date, time-box, done-enough rule, external waits** copied from the PRD verbatim.
4. **Acceptance criteria** copied verbatim from the PRD, each with its AUTOMATED / REPORTED tag and, for AUTOMATED, the exact source the agent will read (which Notion database, which Pipedrive pipeline stage, which QuickBooks report, which URL).
5. **What the operator learns here** and how the mode delivers it (what the agent coaches, what the operator does alone).
6. **Plan format.** The plan lives at `docs/phase-N/epic-M/plan.md`; what it must contain per type (brief section 7: Outreach = list, script, cadence, targets; Research = questions + sources; Setup = steps + checklist; Content = artifact + metric; Finance/Legal = document + terms; Build = the NDLC brief below). The plan must mark, in named blocks, any **ASSUMPTION** it adds (with a register entry) and any **PENDING ACTION** (a task someone must do that this epic is not doing, tracked as a criterion, a Notion Task with owner and date, or a new epic; never a paragraph). Critic passes append as `## Critic Pass N` headings; the count is the cycle; the cap is in `.ledger/config.md`.
7. **Build epics only: the NDLC brief.** A Build epic never builds inside Ledger. Its plan IS a brief for NDLC, containing: the problem in one paragraph; the users; the acceptance criteria (the same ones, restated as NDLC acceptance criteria); constraints (budget, deadline, brand, data the product may and may not touch); the stack and hosting if canon has an opinion, else "NDLC decides"; the target repo; and the instruction: "Run NDLC discovery (`start ndlc` in that repo) for a new product, or `run a solo` for a change to an existing one. Ledger accepts the merged result; NDLC owns planning, building, testing, and merging." Per `references/ndlc-integration.md`. A Ledger session that starts writing code for a Build epic has left its lane.
8. **Scope guardrail.** Embed verbatim in every prompt:
   <!-- SYNC: this SCOPE GUARDRAIL block is duplicated verbatim in ledger-solo (with docs/solos/<slug> as the deviation dir). If you edit it here, edit it there too. -->
   ```
   SCOPE GUARDRAIL
   You may ONLY create or modify the documents, Notion records, and decisions listed in this
   epic's plan, and ONLY address the acceptance criteria above.
   You may NOT commit money, sign anything, or make a promise to a third party beyond what
   this epic's decision tier allows; anything above the tier goes to the named approver first.
   If the user asks you to do anything outside this scope:
   1. STOP. Do not comply.
   2. Say: "This is outside the current epic's scope. I can't do this without a plan update."
   3. Append a timestamped entry to docs/phase-N/epic-M/deviations.md with what was asked,
      why it is out of scope (which criterion, document, or tier it violates), and the
      recommendation: "Bring this to scoping, ledger-replan, or a ledger-solo."
   4. Resume work on the approved plan only.
   ```

#### Step 10a: Self-check every prompt against the PRD

Before the spar, the Notion sync, or any kickoff, verify for EACH prompt: every PRD acceptance criterion for this epic is present with its tag; owner, tier, cost, dates, time-box, done-enough rule, and learning line match the PRD exactly; no silent scope expansion; the reading list includes the PRD path; Build epics carry the full NDLC brief skeleton; the scope guardrail is verbatim. Fix and re-check until every prompt passes. This is the gate; there is no separate human review of prompts.

### Step 11: The mandatory critic spar (the board review)

Invoke ledger-critic on `docs/phase-N/prd-phase-N.md` (document kind `phase-prd`). The critic convenes the Board; pass 1 starts from the consultation's watchlist when Step 8b ran, and every later pass opens with the prior-findings disposition ledger (`references/critic-ruleset.md`, "The Board"). The critic appends `## Critic Pass N` to the PRD and returns a verdict (spoken plainly: the Board approved it, sent it back, or escalated):

- **REVISE:** revise the PRD with the operator and mentor, addressing every numbered finding; regenerate and re-self-check any prompt the revision touched; invoke the critic again. The cycle is counted from the file.
- **APPROVED:** continue to Step 12.
- **ESCALATE:** stop. Present the critic's batched findings and numbered options to the mentor as buttons (absent: the critic's escalation-door gate; this step resumes on its answer); record the decision in `docs/governance/decision-log.md`; resume from the step the decision points at, or hand off to ledger-replan. Never proceed to Notion sync or kickoff past an unresolved escalation, and never skip the spar because the PRD "is basically the closeout's look-forward."

### Step 12: Notion sync (state and pointers; the repo holds content)

Per `references/notion-schema.md`, tagged with the venture:

- **Phases:** the Phase N record, state `scoped`, gate metrics and targets, budget, target date, kill criteria summary, `earns_stage`, the repo path of the PRD, and the plain-English overview verbatim.
- **Epics:** one record per epic: number, name, type, owner, tier, mode, target date, time-box, gate contribution, state `scoped`, the repo path of the prompt, the one-line plain-English summary. Dependencies as `Blocked by` relations (Epics to Epics) from the critical-path section; Tasks for pending actions carry Kind `action`.
- **Metrics:** one record per gate metric and per epic-level metric with source (agent-observed | operator-reported), target, current value (blank until observed or reported).
- **Assumptions:** mirror every register entry this phase tests, with status and the epic that tests it.
- **Tasks:** every PENDING ACTION the PRD named, with owner and date.

- **Decisions:** one row per `D-nnn` this scoping wrote (the phase's door choices, any overrule with its revisit trigger), with the entry's `Category:` matching the select.

Read each record back after writing. Never report a sync you did not verify. No PRD or prompt text goes into a Notion body: pointers, one-liners, and state only. Then commit and push with the commit-and-push block from `references/sync-discipline.md` (`git status --short`, read it; stage by name; commit; `git push origin main`; `git status -sb` clean): the PRD with its passes, every epic prompt, the consultation, the register, and the log; the Notion writes and the push are one step (0.11.0).

### Step 13: Kickoff

1. **Doctor preflight again** (quick mode). Do not kick off through a red preflight.
2. **Pick the first epic(s).** Every epic whose `Blocked by` epics are all accepted and no unresolved external wait starts now; because owners differ, that is usually more than one. An epic whose plan needs its own critic pass (any `agent-drafts` epic, and every Build epic's NDLC brief) moves to `planned`; it goes `in-review` when its plan exists and `in-progress` after the critic approves. An `operator-does` epic whose prompt is its plan moves straight to `in-progress`.
3. **Set Notion states** and read them back, then commit and push the kickoff's decision-log entry in the same step (`references/sync-discipline.md`).
4. **Spawn the epic threads (0.10.0; next-step form 4, doctrine in `references/thread-naming.md`).** One `spawn_task` chip per epic now `in-progress` whose OWNER is the person in this session: `title` EXACTLY `{venture} · epic {N}.{M}` (no star - epic threads run in parallel and never carry it; the star stays on the lifecycle chain), `cwd` = the venture checkout, `tldr` the epic's goal as one imperative sentence, and a lean prompt (you are epic N.M's thread, born titled `{venture} · epic {N}.{M}`; the epic prompt is at `docs/phase-N/epic-M/epic-prompt.md`; owner, target date, time-box; check-ins, coaching, and acceptance for this epic run in you; the predecessor owns your title - do not set one). An epic whose owner is NOT present gets no chip: a chip lands only on the machine that spawned it, so that person is named in the final message with the form-2 phrase for their own machine. A Build epic's handoff wears the DESTINATION's convention instead (`references/ndlc-integration.md`): `title` per NDLC's thread-naming for the brief's route (`{prod} · discovery` new product repo, `{prod} · solo {slug}` existing one), `cwd` = the product repo's local checkout (from `## ndlc` in `.ledger/config.md`; ask once if unknown) - chip only when the person who will run it is present and the checkout exists on this machine, else the form-2 phrase. Arm the repair pass once for the batch (each chip's exact title checked on wake).
5. **Tell the operator the concrete first actions,** by name, per epic now in progress: the first call to make, the first document to open, the first list to build, with the target date and the time-box restated - and which chip below is that epic's thread. For a Build epic without a chip: the repo and the exact phrase to say there (`start ndlc` or `run a solo`).
6. **Name the next readout date** from `operating-rhythm.md` (the operator check-in or pipeline readout that falls first) and what the operator will be asked to report at it.

## Output

- `docs/phase-N/consultation.md` when the consultation ran (the default), per-member watchlists signed by name
- `docs/phase-N/prd-phase-N.md` with the watchlist in its header (each item addressed or flagged), at least one `## Critic Pass`, and a final VERDICT: APPROVED
- `docs/phase-N/epic-M/epic-prompt.md` for every epic, self-checked
- Canon or governance patches, if any, with decision-log entries
- `docs/canon/assumptions.md` updated with every assumption this phase tests
- Notion: Phase N `scoped`; every epic record; every metric; assumptions and tasks mirrored; first epic(s) `in-progress` or `planned`
- The operator told their first actions and the next readout date

## Final message to user

> Phase N scoped. PRD approved by the critic on pass {{cycle}} at `docs/phase-N/prd-phase-N.md`. {{X}} epics, {{Y}} of them starting now because their owners and dependencies allow it: {{list with owner and target date}}. Critical path: {{chain}}. Budget {{$}} plus {{hours}} operator hours; gate judged on {{date}} by {{investor}}.
>
> {{Operator}}, your first actions: {{numbered, concrete, per epic}}. Your next readout is the {{readout name}} on {{date}}, where you will report {{the REPORTED criteria due by then}}.
>
> {{Build epics with a chip: "Epic N.M is a Build epic; its **{{prod}} · discovery** chip below opens the {{repo}} repo. Ledger accepts the merged result." Without one: "Epic N.M is a Build epic. {{Owner}}, on your machine, open the {{repo}} repo and say `start ndlc` / `run a solo`; Ledger accepts the merged result."}}
>
> **Next:** {{the operator's single first action, in footer form per references/next-step.md - form 4 pointing at the right epic chip and **Start locally** when that action lives in a spawned thread}}

## Mid-Phase Gap: adding an unplanned epic

**Why this exists.** An already-scoped phase can turn out to be missing an epic nobody planned: two accepted epics each assumed the other would get the insurance rider, or the partner program needs a one-page agreement nobody scoped, or the gate metric has no epic moving it after a replan. Not scope creep on an existing epic (that is the deviation flow under the scope guardrail), and not a reorder (that is ledger-replan). A genuine hole, appended with the next number.

**When to use this vs. something else:**
- Work already done that was not planned -> the deviation flow (the executor writes `deviations.md`; acceptance classifies it).
- One epic's criteria were wrong -> patch that epic before acceptance; normal scoping territory.
- The gap needs reordering, renaming, or renumbering -> ledger-replan, with its renumber-and-reconcile pass.
- A capability the phase needs that no epic covers -> this section.

### Process

1. Read the PRD and every epic's prompt, plan, acceptance, and deviations in this phase. Confirm the gap is real by walking every epic's scope and deferred items. If something covers it, stop and say so.
2. State in one honest sentence why scoping missed it. This goes on the new epic's PRD entry so the next scoping watches for the pattern.
3. Lock the new epic with every field from Step 5. It takes the next sequential number. If it must run before pending epics, that is a reorder: ledger-replan.
4. Run the assumptions sweep (Step 7) on it.
5. **Patch, do not rewrite, the PRD:** append the entry with "Added mid-phase on {{date}}: {{reason}}." Update the critical path section if the gap sits on it. Existing entries are untouched.
6. Generate and self-check its prompt (Steps 10, 10a).
7. Spar the patched PRD with ledger-critic. The cycle continues from the PRD's existing passes; the critic reads the whole PRD again, across sections, because a new epic can break another's budget or owner load.
8. Notion: the new Epic, Metric, Assumption, and Task records on the existing Phase record; read back.
9. If the phase was about to close, a known scoped gap blocks closeout: tell ledger-closeout to hold until this epic is accepted.
10. Kick it off now (Step 13) if its dependencies are accepted and its owner is free; otherwise name what it waits on.

### Final message to user

> Gap found and scoped as epic N.M: {{name}}, owned by {{owner}}, due {{date}}. PRD patched (existing epics unchanged), critic approved on pass {{cycle}}, Notion updated. {{If closeout was in progress: "Phase N closeout is on hold until this epic is accepted."}} {{Kicked off: first actions. / Waiting: on what.}}
>
> **Next:** {{single action, footer form}}

## Hard rules

1. **No question cap.** Scoping rigor is what makes the phase cheap to run.
2. **Driver is not operator.** Address the operator by name; record who answered. A mentor answering for the operator is a finding, not a convenience.
3a. **Every phase names the stage it earns** (or `none`). A PRD with no `earns_stage` line is a scoping bug; a PRD whose earned stage is not covered by its gate metrics gets a REVISE from the critic's Check 9.
3. **Every epic has every field** from Step 5. A blank cost, a missing owner, "ongoing" as a date, or an untagged criterion is a scoping bug, not a detail for later. The critic will catch it; fix it first.
4. **Owners come from the roles doc.** dic mode: the domain's Decides name; raci mode: R or A. If nobody in `raci.md` owns the domain, scoping stops until governance is patched.
5. **Tiers match the thresholds.** Every epic's tier is checked against `decision-rights.md` for its spend and category.
6. **Agents score, humans report.** Never tag AUTOMATED what the agent cannot observe; never plan for an agent to confirm a human-witnessed outcome.
7. **Build epics hand off; they never build.** The plan is an NDLC brief; the work happens in that product's repo under NDLC. No code, no PRs, no tests in the venture repo.
8. **The critic spar is mandatory and uncapped only by the cycle cap.** No PRD reaches Notion or kickoff without a VERDICT: APPROVED in the file.
9. **Canon patches during scoping are normal**, made directly with a decision-log entry; canon changes smuggled inside a PRD are what the critic escalates.
10. **Notion gets state and pointers, never content.** Verify every write by reading it back.
11. **Scoping ends by starting.** First epic(s) kicked off, first actions named, next readout dated. No second confirmation.
12. **Gap epics append; they never renumber.** Reorders go through ledger-replan. A scoped gap blocks closeout.
13. **No em-dashes.**
13a. **Step 12 and the kickoff push** (`references/sync-discipline.md`; 0.11.0). A scoped phase whose PRD is on one laptop is not scoped. `git add -A` only after `git status --short` was printed and read.
14. **Plain English, cite and define, and the next-step footer** on every human-facing turn (`references/plain-english.md`, `references/cite-and-define.md`, `references/next-step.md`): define every term the operator may not know, carry every criterion's text and every rule's gist on every mention, end with the one next action.

## What this skill does NOT do

- Does not review the PRD. ledger-critic does, and this skill does not proceed without it.
- Does not execute epics. Owners do, per mode; the agent coaches or drafts as the prompt says.
- Does not accept epics. ledger-acceptance does.
- Does not build software. A Build epic hands an NDLC brief to that product's repo.
- Does not reorder, rename, or renumber epics or phases. ledger-replan does, with its renumber pass.
- Does not modify prior phases' PRDs. Locked PRDs stay locked; amendments go in `addendum-<topic>.md` in that phase's folder.
- Does not handle Phase 0. ledger-discovery does.
- Does not draft readouts or close phases. ledger-readout and ledger-closeout do.
