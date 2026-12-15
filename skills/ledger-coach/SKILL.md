---
name: ledger-coach
description: Start and run a coaching track, a mentor-to-mentee relationship with its own goals, rhythm, decision-rights ladder, and epics, living in the Ledger Notion databases beside the ventures (an attached track in the venture's workspace, a standalone track in the mentee's personal workspace with the mentor as guest). Two modes - attached (wraps a venture as a lens; coaching epics reference venture epics; the venture's decision-rights graduation is the track's headline metric; the readout folds into the operator check-in) and standalone (no venture; the track is the thing; canon = the mentee's goals by horizon plus a short growth thesis; phases flexible; readouts = the check-in cadence). Runs the short discovery path, routes epics through the normal typed-epic flow with the critic, drafts readouts, writes the graduation report (what the mentee now decides alone, since when, evidence), closes out per phase, and attaches or detaches a track. Use when the user says "start a coaching track", "coach <name> on <venture>", "coach <name>", "attach this track to <venture>", "detach the track", "coaching readout", "coaching graduation report for <mentee>", "track status", or "close out the season".
---

# Ledger-Coach Skill

> **Layout first (2.0).** Read `references/layout.md` before anything else. On a 1.x venture (`.bdlc/config.md`, no `.ledger/`) read every `.ledger/` path in this skill as `.bdlc/` and `~/.claude/ledger/` as `~/.claude/bdlc/` when the former is absent, and run exactly the 0.12.0 behavior: no 2.0 database, no DCI regeneration, no forecast ladder, no vaults.

## Purpose

A coaching track is the first-class sibling of a venture (brief section 4e). It is NOT a venture kind: a venture is a thing that must make money or deliver outcomes; a track is a relationship between a mentor and a mentee that must produce growth. The growth is measured the way Ledger already measures it for an operator: decision-rights graduation, what the mentee now decides alone, since when, with evidence. Everything else (goals by horizon, typed epics, the critic, readouts, closeout) is the same machinery pointed at a person instead of a business.

Two examples the owner ruled on 2026-08-23: Kira coached on Harbor Lane (attached; the venture is canonical and the track is a lens on it), and a son coached through a football season or Kira coached on life goals (standalone; the track is the thing). One person may be the mentee in several tracks at once, and tracks never pollute each other or a venture.

| A track is | A track is not |
|---|---|
| a mentor-mentee relationship with goals, a rhythm, a decision-rights ladder, and epics | a venture kind (business and mission are kinds; a track is a sibling object) |
| a lens on a venture when attached | a second copy of the venture's epics or gate metrics |
| the thing itself when standalone, with a growth thesis | a business plan for a person |
| measured by decision-rights graduation | measured by effort, attendance, or hours |
| one of several a person may be the mentee in | a container that joins those tracks |

## Trigger phrases

In the frontmatter. Routing:

- "start a coaching track" with no venture named, or "coach {{name}}" -> Discovery, standalone.
- "coach {{name}} on {{venture}}" -> Discovery, attached to that venture.
- "attach this track to {{venture}}" / "detach the track" -> Attach and detach.
- "coaching readout" / "check-in for {{name}}" -> Readouts.
- "graduation report" / "what does {{name}} decide alone now" -> Graduation report.
- "close out the season" / "close out track phase N" -> Closeout per phase.
- "track status" -> hand to ledger-reporting's tracks section; this skill does not report.

## Inputs

- `.ledger/config.md` of the venture repo (attached) or the track repo (standalone): the `## Coaching tracks` section names each track's slug, mentee, mentor, observer, mode, and `attached_to`.
- `docs/tracks/<slug>/`: `track-config.md`, `goals.md`, `growth-thesis.md` (standalone only), `decision-rights.md`, `operating-rhythm.md`, `decision-log.md`, `phase-plan.md`, `phase-N/` (PRD, epics, closeout), `readouts/`, `graduation/`.
- For an attached track: the venture's canon and governance set, read-only; the venture's Epics rows in Notion, which coaching epics reference.
- Notion via the MCP connector: `Coaching Tracks`, `Epics` (with `coaching_track` and `references_epic`), `Decisions`, `Readouts`. Schema: `references/notion-schema.md`.
- `references/kind-profiles.md` only when attached: the track speaks the venture's profile words (investor or funder) because the third seat IS the venture's.

## Reconcile on claim

On claiming the venture, before any step below:

1. Pull first: `git pull --ff-only origin main` (`references/sync-discipline.md`).
2. Read the Notion deltas since the last session of record (task states, epic states, dates, and notes that changed while no session was watching) and fold them into the working picture.
3. A gate this skill opened (a Tasks row with Kind `gate`) that is now `done` with an `Answered` date means its step continues from where it stopped, with the recorded answer; `todo` means say so in one line and stop again; `dropped` means treat it as declined.
4. Flag anything that looks like a replan trigger before doing this skill's own work (design brief principle 11).

## Where a track lives (the one rule)

Same path shape, two possible roots:

- **Attached:** `docs/tracks/<slug>/` inside the venture repo the track attaches to. The venture's `.ledger/config.md` gains the track line. One repo, one history, the venture stays canonical.
- **Standalone:** its own repo (default name `<mentee>-coaching`, one repo per mentee holding every standalone track for that person), with `docs/tracks/<slug>/` at the same path and a `.ledger/config.md` that has no venture section, only `## Coaching tracks`.

Every skill addresses a track by `docs/tracks/<slug>/` and never needs to know which root it is under. A standalone track that later attaches moves its folder into the venture repo (git history carried with `git subtree` or a plain copy plus a decision-log entry naming the old repo), and the old repo is archived, never deleted.

## Roles

| Role | Seat | Owns |
|---|---|---|
| Mentee | the operator seat | executes epics, accepts them, reports the reported fields, graduates |
| Mentor | the mentor seat | coaching, critic-verdict review, with-review approvals, the graduation review |
| Observer | optional third seat (standalone only) | reads readouts; holds no gate. A parent, a partner, a sponsor |

For an attached track the third seat is the venture's investor or funder, unchanged, and the track adds nothing to it. Driver ≠ operator applies as driver ≠ mentee: questions go to the mentee by name; who answered is recorded.

## Tracks are pairwise; chains compose

A track is one mentor and one mentee, and that is the whole object (owner ruling 2026-08-24, answering "Avery mentors Kira AND Kira mentors Atlas?"). A person may be the mentee in one track and the mentor in another; multi-tier mentoring already composes out of pairs, so there is no hierarchy object, no chain record, and no roll-up anywhere. The worked chain: Avery mentors Kira on Harbor Lane (attached, `harbor-lane/docs/tracks/kira/`) while Kira mentors Atlas in a standalone track of her own (`atlas-coaching/docs/tracks/atlas/`). Neither track knows about the other: separate goals, separate decision logs, separate graduation reports, and nothing crosses between them except Kira. Keep them separate tracks even when someone asks for "the mentoring tree"; the tree is a reporting view (ledger-reporting's per-mentee view shows a person's tracks side by side), never a stored thing. And "the mentee now mentors someone" is a legitimate top rung of a track's ladder: when Kira starts coaching Atlas well, that is graduation evidence in Avery's track with Kira, recorded like any other graduation.

Tracks are also DIRECTIONAL (owner ruling 2026-08-24, second feedback sitting): a track runs one way, mentor to mentee, so two people can hold two opposite-direction tracks simultaneously, each with its own canon, rhythm, and graduation ladder, and a role in one track has zero bearing on the other. The worked pair: Avery mentors Sam on Claude mastery in one track. Sam mentors Avery on buying and selling cars in the other. Neither track knows about, waits on, or grades its opposite; nothing crosses between them except the two people.

## Discovery (the short path)

Run ledger-doctor quick mode first (it includes the Coaching Tracks database check). Then, in order, no question cap:

1. **Mode.** Attached or standalone, from the trigger; if unclear, two buttons. Attached requires the venture to exist in Notion Ventures and its repo to carry locked canon; otherwise say "run the venture's discovery first" and stop.
2. **People.** Mentee, mentor, observer (standalone, optional). Write the track line into `.ledger/config.md` under `## Coaching tracks`.
3. **Goals by horizon**, financial AND anecdotal, exactly as checklist section 2 asks an operator: 30 days, 90 days, 1 year, 3 to 5 years (a season-shaped track may rename the horizons: pre-season, season, off-season; the columns stay). A number and a sentence per horizon. Write `docs/tracks/<slug>/goals.md` from `templates/canon/goals.md`. For an attached track, goals sit BESIDE the venture's goals and must not restate them: "Kira runs the pricing test without asking Avery" is a track goal; "one direct-bill placement" stays the venture's.
4. **Rhythm.** The check-in cadence (default weekly), who attends, the format. Write `operating-rhythm.md` with one row for the check-in and, if an observer exists, one optional monthly observer readout. Attached: no new meeting; the row reads "folded into the venture's operator check-in" and the readout is a section of that document.
5. **Decision rights, the starting ladder.** Walk the categories the mentee will decide in this track (attached: the venture's with-review categories that touch the mentee; standalone: the mentee's own, e.g. training plan, schedule, spend, who to ask for help). For each: the tier today and the tier the mentee should reach by the end of the horizon. Write `decision-rights.md` from `templates/canon/decision-rights.md`. Attached: this file points at the venture's decision-rights doc and lists only the categories the track is watching; the venture's doc stays canonical.
6. **Growth thesis (standalone only).** One page from `templates/canon/growth-thesis.md`: where they are, where they are going, why this path, who measures what. Attached tracks have no thesis; `track-config.md` carries `thesis: ../../canon/{{thesis_doc}}` pointing at the venture's.
7. **Which venture epics the track references (attached only).** List the venture's scoped and active epics from Notion; the mentor picks the ones the track is coaching through. Each becomes a coaching epic that REFERENCES the venture epic (Notion `references_epic`); the venture epic is untouched.
8. **Phases.** Standalone: flexible, named by the mentee's calendar (pre-season / season / off-season; Q1 / Q2; "until the move"). Each phase has a goal the mentee can measure, a date, and `earns_stage: none` unless the track defines its own ladder (optional, per track, written in the phase plan's stage ladder block; no default ladder exists for tracks; "the mentee now mentors someone" is a legitimate top rung when a ladder is defined). Attached: phases mirror the venture's phases one-to-one; the track's phase N closes when the venture's does.
9. **Critic spar.** Standalone: invoke ledger-critic on `growth-thesis.md` with goals and decision rights as context; attached: on `goals.md` plus the referenced-epic list. The critic spars a plan for a person exactly as for a business: a real date, a contingency, who measures. A stopwatch time is agent-observed; "confidence" is mentee-reported; the critic refuses a plan where the agent pretends to measure either the wrong way.
10. **Notion sync.** Create the Coaching Tracks row (name, mentee, mentor, observer, mode, `attached_to`, growth thesis link, rhythm, status `active`); for attached, create one Epics row per coaching epic with `coaching_track` set and `references_epic` pointing at the venture epic. Create the first Readouts row for the check-in. Then commit and push the track folder and the config line with the commit-and-push block from `references/sync-discipline.md`; the Notion writes and the push are one step.
11. **Kickoff.** The first Monday-morning brief to the mentee by name: the first epic, the first three actions, what the mentor will do alongside them, which goal moves, the check-in date.

## Epics

Coaching epics go through the normal typed-epic flow (`references/epic-types.md`; prompts from `templates/canon/epic-prompt.md`; plan, spar, approve, execute, accept via ledger-acceptance). The differences:

- **The mentee is the owner** of every coaching epic. Mode defaults to `operator-does/agent-coaches`; `agent-drafts/operator-approves` is allowed only for grunt work the mentor names.
- **Attached epics reference, never duplicate.** A coaching epic "Kira runs the contractor calls unprompted" references venture epic 0.3 (contractor outreach). Its acceptance criteria are about the mentee's behavior (REPORTED by the mentor: "made the calls without a prompt", "decided the follow-up cadence alone") and about the decision log (AUTOMATED: n decide-with-review entries in the category approved without changes). The venture epic's own criteria stay the venture's. The coaching epic cannot close before the venture epic reaches a terminal state, and cannot change the venture epic's plan; a coaching finding that needs the venture plan changed goes to the venture's ledger-replan.
- **Standalone epics are the mentee's own.** "Run a sub-5.0 forty by week 6" is a Setup-shaped epic (steps + checklist) with a stopwatch metric; "Decide the off-season program alone" is a decision-rights epic; "Open the savings account and automate the transfer" is Finance-shaped. Types come from the six in the brief; if none fits, pick the nearest and say which in the prompt.
- **"What the operator learns here"** becomes "what the mentee learns here" and is mandatory, as everywhere.
- The critic's money check still runs. A standalone track has a budget (gear, fees, the mentor's time at a rate if one is agreed) and the question "who pays, what if it fails" gets a real answer or an `unconfirmed` assumption.
- **Homework lands where the bridge can see it (0.11.0, Harbor Lane item 6).** Every artefact a coaching epic asks the mentee to produce (a list, a table, a plan, a log) is created UNDER THE VENTURE'S Ledger PAGE in Notion (attached track) or under the track's page tree (standalone) or as a file in the repo, and the epic prompt says so with the exact location. A mentee who builds it in their own Notion space has built something neither the bridge, the mentor's machine, nor acceptance can read; the coaching turn that hands over the homework names the location by name ("Kira, the referral table lives at Ledger / Homework / Referral partners"). The doctor (check 6) lists pages it can see outside the tree; the fix is to recreate them under it.

## Readouts

Readouts ARE the check-in cadence. ledger-readout drafts them; this skill only says what the track's readout contains and where it lands.

- **Standalone check-in** (mentee -> mentor, per rhythm): epics touched with state; decision-log entries since last time, each with its tier; goals by horizon with the current reading (agent-observed where a number exists, mentee-reported otherwise); one thing learned; one ask of the mentor. Written to `docs/tracks/<slug>/readouts/YYYY-MM-DD-check-in.md` and a Notion Readouts row with the track relation set.
- **Attached check-in:** no separate document. The venture's operator check-in gains a section "Coaching track: {{slug}}" with the same five items, drafted by ledger-readout when it drafts the venture's check-in (it reads the `## Coaching tracks` lines in config and the track's Notion row). The Readouts row is the venture's; the track is named in the summary.
- **Observer readout** (standalone, optional, monthly): one page, the goals by horizon and the graduation bar. The mentee delivers it. The observer holds no gate; the readout is information.
- Missed check-ins are flagged by ledger-reporting like any readout.

## The graduation report (the primary report for every track)

Trigger: "graduation report", and automatically at every track closeout. The report answers three questions per decision category in the track's `decision-rights.md`:

1. **What does the mentee now decide alone?** The categories at `decide-and-inform` today vs at the track's start.
2. **Since when?** The dated decision-log entry that graduated each one (`Graduation event` true in Notion Decisions).
3. **On what evidence?** The with-review decisions in that category the mentor approved without changes, listed by id and date; for an attached track these are the venture's decision-log entries, cited, not copied.

Also: categories that regressed (moved back up a tier) with the reason; categories not yet touched; the count line ("{{n}} of {{m}} categories graduated; {{k}} regressed"). Written to `docs/tracks/<slug>/graduation/YYYY-MM-DD.md`, pointed at from the Coaching Tracks row (`Last graduation report`), and read aloud to the mentee by name: this is the document the track exists to produce.

For an attached track the graduation review is RUN by the venture's ledger-closeout (Step 6) and written to the track; this skill renders it on demand between closeouts from the same data.

## Closeout per phase

"Close out the season" / "close out track phase N":

1. Every coaching epic in the phase is accepted, parked, or killed (ledger-acceptance accepts; ledger-replan parks or kills). Otherwise list and stop.
2. Goals by horizon for the phase, scored: each with its current reading and source; met / not met / partially. No gate vote: a track has no capital stage to fund, so the mentor and mentee each press one button, CONTINUE / ADJUST / END THE TRACK; an absent one gets a stage-decision gate (ledger-inbox's create-gate helper; Notes = the scored goals; phrase `decide the stage for track <slug> phase N`), and the decision is logged at `decide-with-review`.
3. The graduation report (above), mandatory, even when nothing graduated.
4. Decision-rights patches: each graduation is a patch to the track's `decision-rights.md` with the mentor's button. When the mentor is not the person in the session, each patch is a canon-patch gate owned by the mentor (ledger-inbox's create-gate helper; Notes = the diff; phrase `review canon patch <n> for phase N`).
5. Look-back / look-forward with the mentee: what changed, do the goals still hold, what the next phase should be. Changes go through ledger-replan scoped to the track.
6. Write `docs/tracks/<slug>/phase-N/closeout.md`; flip the track's phase in Notion; open the next phase or set the track to `completed` on END THE TRACK.

Attached tracks do not run this on their own: the venture's closeout closes the track's phase N as part of Step 6 and Step 9, and writes the track's closeout document. "Close out the season" on an attached track says so and points at "close out phase N" for the venture.

## Accepting a coaching epic

ledger-acceptance runs it; this is what it checks differently when `coaching_track` is set on the Epics row:

1. **AUTOMATED criteria** are limited to what the agent can read: a number in a shared sheet or connected system, a document that exists, a decision-log entry with a tier and an approval, a state on a referenced venture epic.
2. **REPORTED criteria** name who reports: the mentee (effort, confidence, what they decided and why) or the mentor (whether the decision came unprompted, whether it was approved without changes). A criterion that reads "mentee is ready" tagged AUTOMATED is the same format error as "partner agrees to refer".
3. **The approver** is the mentor for every coaching epic (the track's tier table names no investor). The observer never approves. A mentor who is not the person in the session gets an approve-epic gate (ledger-inbox's create-gate helper; phrase `approve epic N.M`); the coaching epic stays `in-progress` until it is answered.
4. **Attached only:** the referenced venture epic must be in a terminal state (`accepted`, `parked`, `killed`) before the coaching epic can close; otherwise acceptance parks the coaching epic in `waiting-external` with "waiting on venture epic {{n}} {{title}}".
5. On accept: the track's goals table gets the new reading with its source; the graduation bar is recomputed; nothing is written to the venture.

## How this skill calls the others

| Need | Skill | Scope passed |
|---|---|---|
| Spar the growth thesis, a goals file, an epic plan | ledger-critic | the file under `docs/tracks/<slug>/`; the venture's canon as read-only context when attached |
| Accept a coaching epic | ledger-acceptance | the Epics row with `coaching_track` set |
| Draft a check-in or observer readout | ledger-readout | the track's `operating-rhythm.md`; for attached, the venture's check-in with the track section |
| Status, per-mentee view, missed check-ins | ledger-reporting | the Coaching Tracks rows |
| Pause, reorder, rescope a track's phases | ledger-replan | the track's `phase-plan.md` only; never the venture's |
| Attached closeout and graduation review | ledger-closeout (the venture's) | writes into the track folder and the Coaching Tracks row |
| Coaching Tracks database and relations present | ledger-doctor | check 5, the Coaching Tracks line |

## Attach and detach

**Attach an existing standalone track to a venture** ("attach this track to {{venture}}"):

1. The venture must exist with locked canon. The mentee must be the venture's operator (a track coaching someone who is not the operator attaches to nothing; say so).
2. The track keeps its goals, decision-rights history, decision log, readouts, and graduation reports intact. Nothing is rewritten.
3. Add the venture lens: pick the venture epics the track will reference (Discovery step 7); add the "folded into the operator check-in" rhythm row; point `thesis:` at the venture's thesis doc (the growth thesis stays in the folder, marked `superseded by the venture's {{thesis_name}} on {{date}}`; it is history now).
4. Move the folder per "Where a track lives"; update `.ledger/config.md` in both repos; set Notion `Coaching Tracks.mode = attached` and `attached_to`; write a decision-log entry in the track at `decide-with-review` (mentor approves) naming what attached and why.
5. The observer seat, if any, is retired: the venture's investor or funder is the third seat now. Say so to the observer by name in the next readout.

**Detach** ("detach the track from {{venture}}"):

1. History is kept: every coaching epic that referenced a venture epic stays in the track's folder with its state frozen and `references_epic` cleared to a text note naming the venture epic. The venture's epics, decision log, and graduation entries are untouched.
2. The track needs a growth thesis again: run Discovery step 6 and the critic spar on it.
3. Move the folder to the standalone repo (create it if needed), update both configs, set Notion `mode = standalone`, clear `attached_to`, decision-log entry at `decide-with-review`.
4. A venture may be detached from by a track and later re-attached; each move is a dated entry and the graduation history is continuous across moves.

**Rules that hold across both:** a track attaches to at most one venture at a time; a venture may have many attached tracks (one per mentee it coaches); a person may be the mentee in several tracks (attached and standalone) at once and nothing crosses between them except the person. A coaching epic never appears in the venture's epic list, burn, or gate metrics; the venture's reporting shows tracks in their own section.

## The track-config.md file

`docs/tracks/<slug>/track-config.md` is the track's own `venture-config.md`: who, which mode, what it points at. Written at discovery, edited only by attach, detach, and closeout.

```
# Track config: {{slug}}

- mode: attached | standalone
- attached_to: {{venture_slug | none}}
- mentee: {{name}}          (the operator seat)
- mentor: {{name}}
- observer: {{name | none}}  (standalone only; retired on attach)
- thesis: ../../canon/{{thesis_doc}} | ./growth-thesis.md
- rhythm: {{weekly check-in, Monday | folded into the venture operator check-in}}
- ladder: none | {{custom rungs, in order}}
- horizons: 30d, 90d, 1y, 3-5y | pre-season, season, off-season
- driver: {{name}} (who types; questions still go to the mentee by name)
- notion_track_page_id: {{id}}
- history:
  - {{date}} created standalone in {{repo}}
  - {{date}} attached to {{venture}} (D-{{nnn}})
```

The `.ledger/config.md` line that points at it, under `## Coaching tracks`:

```
- <slug>: mentee=<name>, mentor=<name>, observer=<name|none>, mode=<attached|standalone>, attached_to=<venture_slug|none>
```

## Track states (Notion `Coaching Tracks.status`)

| State | Meaning | Set by |
|---|---|---|
| `discovery` | goals, rhythm, ladder, thesis being written | this skill, at step 1 |
| `active` | at least one phase open | this skill, at kickoff |
| `paused` | no open epics by choice; readouts suspended with a dated reason | ledger-replan scoped to the track |
| `completed` | END THE TRACK pressed at a closeout; graduation report final | this skill (standalone) or the venture's closeout (attached) |

Attach and detach do not change the state; they change `mode` and `attached_to`.

## Worked examples

### Attached: Kira coached on Harbor Lane

- Trigger: Avery says "coach Kira on Harbor Lane". Harbor Lane exists, canon locked, Kira is the operator. Mode attached; the track lives at `harbor-lane/docs/tracks/kira/`.
- Goals beside the venture's: 90-day anecdotal, "Kira sets the direct-bill rate for the next unit without asking Avery first"; 1-year financial, "Kira reads the P&L and names the month runway ends, unprompted, three readouts running".
- Decision rights watched: pricing (with-review today, decide-and-inform by Phase 1 close), public content (with-review, graduate after Phase 0), partner agreement signed (with-review, stays).
- Referenced venture epics: 0.3 contractor outreach, 0.4 pricing test. Two coaching epics: "Runs the contractor calls unprompted" (REPORTED by Avery: no prompt needed on calls two and three; AUTOMATED: two decide-and-inform entries in the partner-verbal category) and "Proposes the rate with a basis" (AUTOMATED: a with-review decision in the pricing category carrying three competitor quotes; REPORTED by Avery: approved without changes).
- Readout: a "Coaching track: kira" section inside the weekly operator check-in. No new meeting. Sam's seat is unchanged.
- Closeout: when Phase 0 of Harbor Lane closes, ledger-closeout's graduation review writes to `docs/tracks/kira/graduation/` and to `docs/tracks/kira/phase-0/closeout.md`. The headline metric is the venture's graduation count.

### Standalone: a son through a football season

- Trigger: "coach Mason" (no venture). Mode standalone; repo `mason-coaching`, folder `docs/tracks/fall-season/`. Observer: the other parent, reads the monthly readout, holds no gate.
- Horizons renamed pre-season / season / off-season. Goals: pre-season financial "gear and fees under $400, paid from the summer job"; pre-season anecdotal "runs the sprint ladder without being told"; season "starts three games"; off-season "writes his own January plan and brings it to the check-in".
- Growth thesis: where he is (bench, 5.3 forty, plays when asked), where he is going (starter, 5.0, plans his own week), why this path (consistency in the ladder beats volume; the decision to train is the skill, not the training).
- Decision rights: weekly training plan (with-review -> decide-and-inform by week 6), schedule conflicts (with-review, stays), spend from his own money (decide-and-inform, stays).
- Epics: "Sprint ladder, six weeks" (Setup-shaped; stopwatch forty is agent-observed when logged in the shared sheet; "confidence" is mentee-reported each week), "Own the Sunday plan" (decision-rights epic; AUTOMATED: four consecutive decision-log entries at with-review approved without changes; REPORTED by the mentor: wrote it before being asked).
- The critic on the thesis: asked for the contingency if he gets hurt in week 3 (off-season plan pulls forward; the track pauses, it does not end), who measures the forty (the agent reads the sheet; the parent holds the watch; the mentee does not self-time), and what the season's kill criterion is (none is allowed, but "he stops wanting to" is named as the END THE TRACK trigger).
- Readouts: weekly check-in (mentee -> mentor), monthly observer readout. Closeout at off-season: goals scored, CONTINUE / ADJUST / END, graduation report, next-phase look-forward.

### One mentee, two tracks

Kira is the mentee in `harbor-lane/docs/tracks/kira/` (attached) and in `kira-coaching/docs/tracks/life-goals/` (standalone). Separate goals, separate decision logs, separate Notion rows. ledger-reporting's per-mentee view shows both on one screen; nothing else joins them. A graduation in one is not evidence in the other.

### The chain: mentee in one track, mentor in another

Avery mentors Kira on Harbor Lane (attached). Kira mentors Atlas in a standalone track (`atlas-coaching/docs/tracks/atlas/`, Kira in the mentor seat, Atlas the mentee). Two ordinary pairwise tracks; the chain Avery -> Kira -> Atlas exists only as a fact about who sits where, with no object behind it. If Avery's track with Kira has a ladder, "Kira now mentors someone and runs the check-ins without Avery" is a top rung it can graduate on, evidenced by the Atlas track's own decision log, cited, not copied.

## Hard rules

1. **A track is not a venture kind.** It has no thesis of its own when attached, no stage ladder by default, no capital gate. Anyone who asks for "a coaching venture" gets a track.
2. **Attached tracks reference; they never duplicate or alter.** Venture canon, epics, plans, and gate metrics are read-only from a track. A coaching finding that needs a venture change goes to the venture's replan.
3. **Graduation is the headline.** Every readout carries the graduation bar; every closeout runs the graduation report; the report is never skipped because nothing graduated.
4. **Agents score, humans report.** A stopwatch time, a count, a document's existence, a decision-log entry: agent-observed. Confidence, effort, how it felt, what the coach said: mentee-reported or mentor-reported, never filled by the agent.
5. **The mentee is the operator seat.** Questions go to the mentee by name; the mentor may drive; who answered is recorded.
6. **Canon discipline.** The track's goals, decision rights, rhythm, and (standalone) growth thesis are locked after their critic pass; patches only at closeout or through replan.
7. **Tracks never pollute.** One mentee, several tracks: separate folders, separate Notion rows, separate decision logs. The only shared object is the person. Pairwise always: a person may be mentee in one track and mentor in another; chains compose from pairs with no hierarchy object.
8. **Notion is written by the session, read by humans.** No Notion: repo-only with a loud warning, and the check-in still happens.
9. **Plain English.** Track, attached, standalone, mentee, growth thesis, graduation report: defined from `references/plain-english.md` on first use.
10. **No em-dashes.**
10a. **The operator's space is not the venture's** (0.11.0). Homework, tables, and notes a mentee produces for a track live under the Ledger page (or the track's page tree) or in the repo, never in the mentee's personal Notion space; every handoff names the location. Every step that writes the track folder commits and pushes it (`references/sync-discipline.md`).
11. **The next-step footer (every turn).** Per `references/next-step.md` (plugin root): the single next human action last; "Next: nothing" plus what will ping them when idle. Turns ending in buttons are exempt.
12. **Cite and define (every turn).** No bare epic number, decision id, or rule name in prose for a human; every mention carries its identity, per `references/cite-and-define.md` (plugin root).

## Outputs

- `.ledger/config.md` `## Coaching tracks` line(s)
- `docs/tracks/<slug>/`: `track-config.md`, `goals.md`, `decision-rights.md`, `operating-rhythm.md`, `decision-log.md`, `phase-plan.md`, `growth-thesis.md` (standalone, with critic passes), `phase-N/prd-phase-N.md`, `phase-N/epic-M/*`, `phase-N/closeout.md`, `readouts/*`, `graduation/*`
- Notion: a Coaching Tracks row; Epics rows with `coaching_track` (and `references_epic` when attached); Readouts rows; Decisions rows for attach, detach, closeout buttons, and graduations

## What this skill does NOT do

- Does not run the critic (ledger-critic), accept epics (ledger-acceptance), draft readouts (ledger-readout), report status (ledger-reporting), or change a roadmap (ledger-replan). It calls them with the track as scope.
- Does not close an attached track's phase on its own (the venture's ledger-closeout does, and writes to the track).
- Does not write into a venture's canon, epics, or gate metrics, ever.
- Does not create a venture. "Coach {{name}} on {{venture}}" with no such venture stops and points at ledger-setup and ledger-discovery.
