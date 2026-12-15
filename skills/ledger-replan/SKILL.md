---
name: ledger-replan
description: Roadmap surgery for a Ledger venture, with hard pushback and a mandatory renumber-and-reconcile. Reorder, rename, pause, park, kill, or pull forward epics; rescope or reorder phases; change gate metrics (investor's tier only); make the matching canon edits explicitly; reconcile the phase plan, PRDs, epic prompts, and Notion in the same run; write a decision-log entry with its tier; re-run the critic on any PRD that changed. Deliberately high bar: the first question is whether this is a real change in the world or impatience, and which gate metric or assumption changed. Use when the user says "replan", "reorder the epics", "pull the realtor program forward", "pause epic N.M", "park that epic", "kill epic N.M", "rename epic N.M", "move epic N.M to phase N+1", "rescope phase N", "change the gate metric", "extend the phase", "reshuffle the roadmap", or when closeout's look-forward, a NO-GO vote, or a critic escalation decides the plan must change.
---

# Ledger-Replan Skill

> **Layout first (2.0).** Read `references/layout.md` before anything else. On a 1.x venture (`.bdlc/config.md`, no `.ledger/`) read every `.ledger/` path in this skill as `.bdlc/` and `~/.claude/ledger/` as `~/.claude/bdlc/` when the former is absent, and run exactly the 0.12.0 behavior: no 2.0 database, no DCI regeneration, no forecast ladder, no vaults.

## Purpose

The only door through which the roadmap changes. Plans should change when the world changes: a partner says no, a regulation appears, a gate metric turns out to be unmeasurable, a phase teaches you the next one is ordered wrong. But in a business the commonest reason to replan is impatience dressed as insight, and roadmap edits are how ventures quietly drift away from the thesis the investor funded. So this skill runs with a deliberately high bar, and it never leaves the plan inconsistent: every replan ends with a renumber-and-reconcile pass across the phase plan, the PRDs, the epic prompts, and Notion. A replan that skips it has failed, whatever else it did.

## Trigger phrases

In the frontmatter. Additive gaps (a missing epic discovered mid-phase) go through ledger-scoping's gap flow, which calls back here only when insertion forces reordering. A Build epic's software scope is NDLC's to replan (ndlc-replan in that repo); this skill changes only the Ledger epic around it.

## Inputs

- `docs/phase-plan.md`, every `docs/phase-N/prd-phase-N.md`, every `docs/phase-N/epic-M/epic-prompt.md` and `plan.md`
- `docs/canon/*.md`, especially `assumptions.md`, `goals.md`, `investment-thesis.md`, `economics.md`
- `docs/governance/decision-rights.md` (which tier each kind of change sits at), `decision-log.md`
- `.ledger/config.md` (people, tiers, cycle cap)
- Notion via the MCP connector: Phases, Epics, Decisions, Assumptions, Metrics

## Reconcile on claim

On claiming the venture, before any step below:

1. Pull first: `git pull --ff-only origin main` (`references/sync-discipline.md`).
2. Read the Notion deltas since the last session of record (task states, epic states, dates, and notes that changed while no session was watching) and fold them into the working picture.
3. A gate this skill opened (a Tasks row with Kind `gate`) that is now `done` with an `Answered` date means its step continues from where it stopped, with the recorded answer; `todo` means say so in one line and stop again; `dropped` means treat it as declined.
4. Flag anything that looks like a replan trigger before doing this skill's own work (design brief principle 11).

## Entry paths

Four doors, one flow:

1. **Human phrase.** Any frontmatter trigger. Starts at Step 1 with the pushback addressed to whoever asked.
2. **Closeout's look-forward.** ledger-closeout hands over a list of proposed changes with the why already written from the phase's artifacts. Step 1 still runs, shorter: the world change is usually already named; the cost and the tier are not.
3. **A NO-GO vote.** The gate did not pass. The change is "this phase does not close as written"; the options are rescope, extend, or change gate metrics (investor's tier). Step 1 asks which and why.
4. **A critic escalation.** ledger-critic's check 1 (a plan proposes a canon change) or an unconfirmed-assumption escalation landed with the mentor, who decided the plan is right and the roadmap is wrong. The mentor's verdict is the why; Step 1 confirms the tier.

## A worked pushback (the shape every Step 1 should take)

> Operator: "Let's pull the realtor program forward; the contractor outreach is going slowly."
>
> Skill: "Real change or impatience? The contractor epic is 9 days into a 21-day time-box with two of five calls done, which is on pace. What changed in the world?"
>
> Operator: "Two contractors said they only get referrals through adjusters, not the other way."
>
> Skill: "That is a real change: it refutes assumption A-4 ('contractors are the primary referral source') in the register. The cost of pulling the realtor program forward: it depends on the listing copy from the Content epic, which is not started, and it moves nothing on gate metric 'partner referrals per month' until a realtor actually refers. The smaller change that gets the same outcome: keep the contractor epic running to its time-box with the adjuster angle added to the script, and scope an adjuster outreach epic as a mid-phase gap (ledger-scoping) - it moves the same gate metric. This is decide-with-review: Kira proposes, Avery approves. Which do you want?"

The skill names the assumption, the gate metric, the cost, the tier, and a smaller alternative before it defers. Every pushback does all five.

## Step 1: The pushback (not a formality)

Before touching anything, interrogate the change like a mentor who has watched a hundred first-time operators:

1. **Real change or impatience?** Ask it in those words. What happened in the world since the plan was written? "I'm bored of outreach" gets pushed on; "two of three contractors said they only refer through adjusters" is a real why.
2. **Which gate metric or assumption changed?** Every legitimate replan traces to a row in `docs/canon/assumptions.md` that flipped, a gate metric that is being measured and says something, or a kill criterion approaching. If the operator cannot name one, say so plainly and ask whether this is a replan or a feeling to note in the next check-in.
3. **State the cost out loud.** Dependencies that break (an Outreach epic whose list came from a Research epic now parked), a gate contribution that disappears (which phase metric now has nothing moving it), canon that must change, money (budget lines that move, burn already spent on the epic), time (target dates that slip, the critical path after the change), and the operator's learning objective that vanishes with a killed epic.
4. **Name the tier.** From `decision-rights.md`: reordering within a phase is usually `decide-with-review` (operator proposes, mentor approves); parking or killing an epic with a gate contribution, rescoping a phase, or any change to a gate metric, budget, or target date is `escalate` (mentor and investor). Say who must agree before this goes live, by name. If any of them is not in the session, the pushback is written into a tier-decision gate for each (ledger-inbox's create-gate helper; Notes: the world change, the cost, the smaller alternative, the recommendation; phrase `decide <task name>`), and Step 2 does not run until every gate is answered Approve.
5. **Push back materially when warranted.** If the change weakens the investment thesis, removes the only epic moving a gate metric, or is a scope expansion wearing a reorder costume, say so and propose the smaller change that gets the same outcome. You are not a turnstile.
6. **Then defer.** If the people at the named tier confirm after hearing the pushback, execute cleanly and completely. High bar, not a wall.

## Step 2: The surgery

Supported operations, in any combination:

- **Reorder epics** within a phase, or move an epic between phases.
- **Pull forward**: promote an epic to next-up, naming every dependency it had that now will not exist yet; each is accepted (an assumption added to the epic's prompt and to the register as `unconfirmed`) or patched.
- **Pause** an epic: it leaves the active sequence temporarily, keeps its number and its Notion row (`parked` with a resume condition written in).
- **Park** an epic: out of the phase, prompt retained under `docs/backlog/`, Notion `parked` with the why and the phase it might rejoin.
- **Kill** an epic: Notion `killed`, the why recorded, its gate contribution reassigned or the gate metric flagged as unmoved. Killing is `escalate` when the epic had a gate contribution.
- **Rename** epics or phases, thoughtfully; names appear in prompts, PRDs, readouts, and Notion.
- **Rescope or reorder phases**, including the heavier pivots coming out of closeout's look-forward or a NO-GO vote: new gate metrics, new targets, new dates, new kill criteria.
- **Change gate metrics, budgets, or target dates**: investor's tier only. Recorded with the old and new value and the metric's source.
- **Canon edits** the change implies (`assumptions.md`, `goals.md`, `offer.md`, `economics.md`). Canon changes are exactly what the critic's check 1 escalates on when a plan makes them silently; here they are legitimate, tier-approved, and explicit.

Constraints:
- An epic currently `in-review` (the critic is mid-loop on it) is never restructured mid-flight. Let the verdict land, or escalate it to the mentor first; say so and wait.
- An epic in `waiting-external` may be parked or killed (that is often the point), but the external party and what was promised to them is written into the park or kill note so the operator can close the loop with them.
- **Accepted epics are history.** They keep their numbers and are never edited; the roadmap AHEAD is what changes.
- A phase on the go-forward roadmap keeps at least two epics and at least one gate metric with an epic moving it; a replan that leaves a phase with neither folds it into a neighbor or says why not.

## Step 3: The mandatory renumber-and-reconcile pass

Not a courtesy. The skill may not report success without all six:

1. **Recompute the canonical order**, then renumber every PENDING phase and epic strictly sequentially. No gaps, no duplicates, no "2.5" wedged between 2 and 3.
2. **Cascade through every artifact that carries a number or a name:** `docs/phase-plan.md`, each PRD's epic list, `docs/phase-N/epic-M/` directory paths and the prompts inside them (including "gate contribution" and dependency lines that name other epics), readout templates that list epics, Notion Phases and Epics titles and relations, and Epics `Blocked by` relations (the dependency lines and the relations must agree after the renumber).
3. **Write the rename map** (old -> new, with the why) at `docs/replans/<date>-<slug>.md`, so history and any in-flight conversation still resolve.
4. **Respect the pins**: the in-review epic untouched, accepted epics keep historical numbers.
5. **Decision-log entry**: what changed, why (the world change named in Step 1), tier, who decided (by name and role), date, pointer to the rename map. Mirrored to Notion Decisions.
6. **Consistency check, doctor-style:** walk phase plan, PRDs, prompts, directories, backlog, and Notion; any gap, duplicate, or dangling reference fails the replan loudly. Fix it now.

## Step 4: Critic spar if a PRD changed

If any phase PRD changed content (not just numbering), invoke ledger-critic on it in session before reporting done. The critic's pass appends to the PRD; a REVISE verdict means the replan is not finished until the PRD is revised and re-sparred within the cycle cap. An ESCALATE goes to the mentor. A replan that ships an un-sparred PRD has reintroduced exactly the unreviewed change the critic exists to catch.

Epic prompts that changed materially (new dependencies, new acceptance criteria) get the same treatment at the epic level when the operator or mentor asks; a renumber alone does not need a spar.

## Step 5: Sync and report

1. Write everything to the repo.
2. Sync Notion: retitle and relink Phases and Epics, rewrite `Blocked by` for every renumbered epic, set `parked` / `killed` states with their notes, update Assumptions for anything added or flipped, the Decisions row for this replan (with the entry's `Category:` matching the select), Tasks for any pending action the surgery created. State and pointers; content stays in the repo.
2a. Then commit and push with the commit-and-push block from `references/sync-discipline.md` (`git status --short`, read it; stage by name; commit; `git push origin main`; `git status -sb` clean): the phase plan, every renumbered PRD, prompt, and directory, the canon edits, the rename map, and the log; the Notion writes and the push are one step (0.11.0). A replan that is not on origin leaves every other machine on the old numbering.
3. Report to the humans at the tier that decided: what changed, the new order, the rename map path, every dependency accepted or patched, the critic verdict on any changed PRD, the gate metrics now and who is moving each, and what happens next (which epic is now up, and whether its owner knows).

## Hard rules

1. No replan without a stated, recorded why that names a world change, an assumption, or a gate metric. It goes in the decision log with its tier.
2. The renumber-and-reconcile pass is mandatory and total. A numbering gap or a Notion row pointing at a renamed epic is a failed run.
3. Never restructure the in-review epic. Never edit accepted history.
4. Pushback is required; deference after real confirmation at the right tier is also required. High bar, not a wall.
5. Gate metrics, budgets, and target dates change only at the investor's tier, with old and new values recorded.
6. Canon edits happen here explicitly, tier-approved, or not at all.
7. A changed PRD is sparred before the replan reports done.
8. Repo and Notion sync in the same run. A replan that updates one and not the other manufactured the drift this system exists to kill.
9. **Plain English.** Tier, gate contribution, park vs kill, critical path: defined from `references/plain-english.md` on first use and whenever asked.
10. **No em-dashes.**
10a. **Step 5 pushes** (`references/sync-discipline.md`). Renumbered directories are exactly where a blind `git add -A` stages an iCloud ` 2/` duplicate; print and read `git status --short` first.
11. **The next-step footer (every skill, every turn).** Per `references/next-step.md` (plugin root): The single next human action as the absolute last content; "Next: nothing" plus what will ping them when idle is correct. Turns ending in buttons are exempt.
12. **Cite and define (every skill, every human-facing turn).** Never a bare Notion row ID, epic number, metric name, criterion number, or rule name: link plus one-clause identity for every epic, target plus source for every metric, briefest gist for every rule - on every mention. Full doctrine: `references/cite-and-define.md` (plugin root).

## Outputs

- Edited `docs/phase-plan.md`, PRDs, epic prompts, directory moves, `docs/backlog/` entries for parked epics
- `docs/replans/<date>-<slug>.md` rename map
- Decision-log entry with tier, mirrored to Notion Decisions
- Assumption register updates, mirrored to Notion Assumptions
- Critic pass appended to any changed PRD
- Notion Phases and Epics retitled, relinked, restated

## What this skill does NOT do

- Does not add new epics from scratch (ledger-scoping's gap flow; it calls back here for reordering).
- Does not accept epics (ledger-acceptance) or run the phase gate (ledger-closeout).
- Does not run the critic itself beyond invoking ledger-critic on a changed PRD.
- Does not replan a Build epic's software scope (ndlc-replan in the product repo; this skill changes the Ledger brief and hands the new brief over).
- Does not relax the cycle cap or other config (edit `.ledger/config.md` deliberately instead).
