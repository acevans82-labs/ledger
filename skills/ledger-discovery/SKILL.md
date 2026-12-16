---
name: ledger-discovery
description: Run the discovery sequence for a new Ledger venture, once per venture. Leads with context first (2.0.7): asks what the person already has (a business plan, council runs, a client list, books, contacts, project plans, recordings), reads only what they point at, asks what has changed since, and interviews only the gaps. Includes the belongs-in-the-Ledger gate run before everything (references/belongs-in-the-ledger.md: software built for yourself or a friendly with no intent to invest is an NDLC project, politely declined; an NDLC product graduates only with a spark the owner decides to invest in, entering as Existing Business with the proof point), entry-point routing (Fresh Idea, Existing Business, Takeover, Turnaround), a Stage 0 thesis sniff test that runs ledger-validate on the proof point and top assumptions before deciding, the Stage 1 deep interview driven by the business-plan checklist (goals by horizon, target dates, contingencies, kill criteria, roles, driver-vs-operator mode), Stage 2 canon and governance generation with ledger-validate over the assumptions register and then a mandatory critic spar on canon and the investment thesis, and Stage 3 phase plan, Phase 0 PRD, typed epic prompts (Research epics only for field tests validate could not settle from a desk), critic spar on the PRD, Notion sync, and kickoff. Use when starting any new Ledger venture regardless of starting context. Also trigger when the user says things like "start the ledger", "start bdlc", "new venture", "begin business discovery", "run discovery for the business", "I have a business idea", "turn my side business into a real one", "generate the business canon", "write the investment thesis", "build the phase plan for the venture", "scope phase 0 of the venture", or advances through any discovery stage. Runs on a venture already set up; a repo with no config goes to ledger-setup first.
---

# Ledger-Discovery Skill

> **The Ledger leads (2.0.7; overrides anything below where they differ; `references/journey.md`).** Three kinds of question only (`references/journey.md`, "How the Ledger asks"): **one choice**, a single multiple-choice question in ask mode with the recommended option first and marked; a **quick batch**, several quick-hit questions in one turn, each with an ID, options lettered with one marked recommended, so the person dictates every answer in one reply ("1A, 2C, 3: Dana Ruiz"); or a **story**, one open question alone in its turn that asks the person to dictate at length ("be as verbose as you like") and lists what to cover. Choose the lightest kind that gets the answer. **Later** is always an option, with the date it comes back, on every turn that asks anything, batches included. Defaults are offered as a lettered option ("Z. Use the recommended answers"), never as a word to type. Never hand the person a phrase to type or a new thread to open in order to continue: offer the next step as a yes ("Start discovery now? **Yes** / **Later**") and run it in this session on yes; a chip or a new thread only when the person asks for one. A gate below that names a phrase (for example "ready to generate canon") is passed by the person's yes to the offered question. Show what will be written, then write on yes: the playback lists every file and row, bookkeeping included (`.ledger/setup-state.md`, `~/.claude/ledger/registry.md`, a README edit), and nothing outside it is written; a choice the person never answered is set only when the playback showed its default. When the person answers only "OK" or "what now", restate the pending question in one line with its default. Never a numbered list of story questions to answer together: a story question stands alone; a batch holds only quick-hit questions with IDs. Never end a turn on "nothing else is pending": offer the next unfinished journey step, or when every step is done, the next date something will happen and one question ("Anything else before Monday's convene?").

> **Layout first (2.0).** Read `references/layout.md` before anything else. On a 1.x venture (`.bdlc/config.md`, no `.ledger/`) read every `.ledger/` path in this skill as `.bdlc/` and `~/.claude/ledger/` as `~/.claude/bdlc/` when the former is absent, and run exactly the 0.12.0 behavior: no 2.0 database, no DCI regeneration, no forecast ladder, no vaults.

## Purpose

Run the initial discovery sequence for a new Ledger venture, once per venture. This is a 4-stage state machine that takes a business from any starting point (an idea on a napkin, a hobby that has started making money, a business someone handed you, a business that is failing) to "we have locked canon and governance docs that survived a critic spar, a phase plan with gate metrics and kill criteria, a locked Phase 0 PRD that survived a critic spar, every Phase 0 epic prompt generated and self-checked, Notion mirroring all of it, and the first epic in progress with the operator told exactly what to do Monday morning." The first step is route detection, which adjusts the interview focus, the canon approach, and the shape of Phase 0 for the rest of the flow.

Everything runs in your interactive Claude Code session. Where NDLC's discovery ends by handing an epic to cloud routines, Ledger's ends by handing an epic to a person: the operator, who executes it with the agent coaching (default mode) or drafting (grunt-work mode). Read `references/design-brief.md` (plugin root) section 1 before adapting any NDLC habit here: a business is executed by people making calls, signing partners, and spending money, not by a builder merging code.

## Trigger phrases

Trigger phrases are in the frontmatter description; each advances the state machine. Stage-advancing phrases to recognize: "ready to generate canon" -> Stage 2; "canon done build phase plan" (or "scope phase 0" if the plan already exists) -> Stage 3; "sniff test" / "is this worth it" / "I have a business idea" -> Stage 0. Everything else ("start the ledger", "new venture", "begin business discovery") runs the preflight, then route detection, then Stage 0 or Stage 1 per the route.

## Preflight: ledger-doctor

Before route detection or any stage runs, run the ledger-doctor preflight (see the ledger-doctor skill; do not duplicate its logic here). Doctor verifies: `.ledger/config.md` exists and names three roles, the Ledger page and its databases exist in the venture's workspace, the Notion path answers per `notion_mode` (the repo bridge for a shared venture, the official connector for a solo one), the venture is registered in `~/.claude/ledger/registry.md`, and the `docs/` scaffold is present. Anything it cannot fix routes to ledger-setup. A venture with no Notion connected may proceed in repo-only mode, but only after a loud one-paragraph warning that no human surface exists and every Notion step below becomes a no-op recorded in `docs/discovery/venture-config.md` under "Notion: not connected".

Sync first (0.11.0, `references/sync-discipline.md`): the doctor's check 15 runs in the preflight, so a shared venture with unpushed commits or a checkout behind origin is NOT READY before any stage starts; `git pull --ff-only origin main` is the first git act of every discovery session, and every stage boundary below ends with the commit-and-push block. Content that is not on origin does not exist to the other machine.

If `docs/intake/inventory.md` exists, ledger-intake has run. Read it and `docs/discovery/venture-config.md` before the interview: intake-derived facts are pre-answers, not answers (see Stage 1 step 5).

## Reconcile on claim

On claiming the venture, before any step below:

1. Pull first: `git pull --ff-only origin main` (`references/sync-discipline.md`).
2. Read the Notion deltas since the last session of record (task states, epic states, dates, and notes that changed while no session was watching) and fold them into the working picture.
3. A gate this skill opened (a Tasks row with Kind `gate`) that is now `done` with an `Answered` date means its step continues from where it stopped, with the recorded answer; `todo` means say so in one line and stop again; `dropped` means treat it as declined.
4. Flag anything that looks like a replan trigger before doing this skill's own work (design brief principle 11).

## Onboarding before the interview (0.12.0)

Every person in `## People` of `.ledger/config.md` is onboarded on their own machine (a `machines:` line, written by ledger-setup's second-machine path) by a deadline per role: the operator before Stage 1 starts, the mentor before the first critic spar, the investor or funder before the Phase 0 PRD spar. The doctor's check 19 reports YELLOW any time a person has no `machines:` line, and NOT READY for the operator at Stage 1 and at kickoff; the fix is the README bootstrap block sent to that person. Why: Harbor Lane's operator was onboarded four weeks after setup and the interview was born on the mentor's keyboard.

## The belongs-in-the-Ledger gate (before everything)

Before the kind, the route, or Stage 0, run the gate from `references/belongs-in-the-ledger.md`. Four questions, asked plainly, answers recorded: (1) is this software you are building for yourself or a friendly, with no intent to make it a business or a mission? A yes ends it: say, kindly and in one short paragraph, "this is an NDLC project, not a venture", name the question it failed, point at NDLC in the product's own repo, and create nothing, not even a parked Ventures row. (2) Does someone other than you depend on it AND do you intend to invest in growing it (money, a second person, or your committed time)? A no is NDLC only, or nothing. (3) Is the intent profit or outcome? That answer pre-fills the kind question below. (4) Does it already have a proof point? A yes routes to Existing Business with the proof point carried into Stage 0's proof-point interview; a no routes toward Fresh Idea. The gate reads intent, which only the owner can report: never infer "no intent" from silence, and never upgrade a hobby to a venture to be encouraging. An NDLC product declined today may graduate later, but only with a spark the owner decides to invest in (`references/ndlc-integration.md`, "The graduation path: product to venture").

## Kind first: business or mission

Before the route, ask the kind (brief section 4d) as two buttons: **Business** (sells something and keeps the margin; the default) / **Mission** (a philanthropy, non-profit, or cause that delivers an outcome and must keep being funded: openharbor.example, an IVF foundation). Infer it when the description makes it obvious and confirm in one line; never guess silently. Write `kind:` to `.ledger/config.md` and `docs/discovery/venture-config.md`, set Notion `Ventures.kind` at the first sync, and load the profile from `references/kind-profiles.md` (plugin root) for the rest of the run and every downstream skill:

- business: third role Investor, thesis = `docs/canon/investment-thesis.md`, gate words revenue / volume / margin, ladder ends Investable, investor readout.
- mission: third role Funder (a donor, a grant, a board, or the founder's own money), thesis = `docs/canon/impact-thesis.md` (theory of change, the outcome and for whom, cost per outcome, who pays and why they keep paying, sustainability), gate words outcomes delivered / cost per outcome / funding coverage, ladder ends Sustainable (Endowed optional), funder readout.

The kind swaps words only. Every stage below runs identically; where this skill says investor, investment thesis, or Investable, read the profile's word. Checklist section 8 is asked in the profile's terms (for a mission: the outcome and the population instead of the proof point's revenue, "why do they keep paying" instead of the repayment trigger).

## Context first (2.0.7; `references/journey.md` J1 and J2)

Right after the kind, before the route, the Ledger asks what the person already has, goes and gets it, and asks what has changed since. The route below is then inferred from what came back and confirmed in one line. Avery's ruling 2026-12-15: "It should say, 'What context do you have? Do you have any business plans? Have you run any councils?' Then I'll tell it where to get all this stuff."

0. **The profile** (`references/journey.md` J0b) when `docs/discovery/venture-config.md` has no `profile:` lines; it sets the route below.
1. **What do you already have?** (Skipped when setup already asked it and `docs/discovery/venture-config.md` records the answer; start at step 2.) One multi-select question, "Just an idea" its own button: a business plan or deck; council runs; a customer or client list; books (QuickBooks or a spreadsheet); contacts; project plans or a task list; meeting recordings; a website or listings; contracts or leases; just an idea. "Just an idea" writes `context: idea only` to `docs/discovery/venture-config.md` and goes to the route.
2. **Where is it?** For each item picked, one per turn: a file or folder path, a connector (QuickBooks, Drive, Granola, Attio, Calendar, a contacts source), a URL, or a council workspace. Never search for a source the person did not point at. A council run: the person names the workspace (or its path), the Ledger lists that workspace's efforts with their newest round date, and the person picks (`references/council-tether.md`, "Detecting the council"). A connector not yet connected: offer it then (ledger-setup item 14's prompt), or Later.
3. **Read and inventory.** Run ledger-intake on every source named (its council class reads the effort's brief, each round's ledger and dashboard, and its consults). Verdicts and scores from a council are claims for the interview to confirm, never facts; they are cited as `(source: council <effort> <round>, <date>)`.
4. **Play it back** in one screen: per checklist section of `references/business-plan-checklist.md`, what the sources say, one line each with its citation, then the date of the newest source and the sections no source touched.
5. **What has changed since <newest source date>?** Open question, then one follow-up per change that touches a checklist answer. Write it into `docs/discovery/interview-transcript.md` as `## What changed since <date>` with `(answered: <name>)` per line.
6. **First goals and scenarios** (`references/journey.md` J1b) when `docs/discovery/venture-config.md` has no `first_goals:` line: what the sources say about goals and risks is proposed as the recommended option, the person confirms or changes it, and at least one tangible six-month scenario is named before the interview goes on.
7. **The interview then asks only the gaps.** Stage 0 and Stage 1 skip every checklist item a source answered; those are confirmed in batches of up to ten ("These eight came from the council run of 2026-10-24. Still true?" **Yes, all** / **Edit some**), and only the rest are asked, in the three kinds (a quick batch for facts, a story question alone for reasons).

Commit and push the inventory and the transcript section (`references/sync-discipline.md`) before the route.

## Entry-point routing

Before any stage begins, detect which route the venture enters through. Ask the user or infer from context:

| Route | Signal | What is different |
|---|---|---|
| **1. Fresh Idea** | No revenue, no customers, maybe a name | Stage 0 is mandatory. Canon is 100% interview-derived. The proof point is a hypothesis, and the Assumptions Register is the longest document produced. Phase 0 = prove the first unit. |
| **2. Existing Business** | A hobby or side business becoming real (the Harbor Lane case): some revenue, some customers, no structure | Stage 0 is a proof-point interview, not a sniff test: what already happened, and does it repeat. Intake is strongly recommended first. Canon separates "how it runs today" from "how it should run." Phase 0 = make the existing thing repeatable and measured. |
| **3. Takeover** | Inheriting or buying someone else's business | Intake is mandatory (contracts, leases, books, lists). Interview emphasizes original intent, what the prior owner knew that is not written down, and obligations already signed. Canon captures as-is before to-be. Phase 0 = audit and stabilize. |
| **4. Turnaround** | A business that is losing money or has stalled | Read the books and the pipeline first. Interview focuses on what went wrong, what is salvageable, and what the runway actually is. Canon carries both the intended and the actual state. Phase 0 = stop the bleeding; kill criteria are the first thing written, not the last. |

Write the detected route to `docs/discovery/venture-config.md` together with the roles from `.ledger/config.md` and the driver/operator mode (next section). If the user's description does not clearly match a route, present the four options as buttons and ask. Do not guess.

## Driver ≠ operator mode

Read the three roles from `.ledger/config.md` (operator, mentor, investor; one person may hold several). Ask once, as buttons: "Who is answering today?" If the person driving the session is not the operator (the Harbor Lane default: Avery drives, Kira answers), enter driver-≠-operator mode for the whole run:

- Every interview question is addressed to the operator by name ("Kira, what happened with the first family?"), never to "you".
- Every recorded answer carries who answered: `(answered: Kira)` or `(answered: Avery on Kira's behalf - confirm with Kira)`. A mentor answering for the operator is a pre-answer, not an answer; it lands in the Assumptions Register as `unconfirmed` until the operator confirms it.
- The transcript at `docs/discovery/interview-transcript.md` records the who-answered on every line.
- At the end of each stage, list the questions the operator has not personally answered and offer to pause until they can.
- **The driver switch is recorded (0.11.0, Harbor Lane item 7).** On a shared laptop the keyboard changes hands mid-interview. Every section of `docs/discovery/interview-transcript.md` opens with a `driver:` line naming who is typing for that section, and the line is rewritten the moment the keyboard changes hands ("driver: Kira from Q14"). `answered by:` stays per answer; `driver:` is per section. Without it, three re-attributions cost an afternoon.
- **Recorded calls are the default source in this mode (0.11.0).** When the operator is not at the keyboard, the interview's best raw material is a recorded conversation the operator already had (a Granola or other meeting transcript, a voice memo). Ingest it first: read the transcript, map each passage to a checklist item, write it into the interview transcript as `(answered: Kira, from the recorded call of <date>)`, and ask the operator only what the recording did not cover. Harbor Lane's Stage 1 ran this way and it worked; it is the default, not a fallback.
- **The homework handoff.** When a stage pauses for the operator to answer alone (a list to build, a table to fill, numbers to pull), the homework is created UNDER THE VENTURE'S Ledger PAGE in Notion (a page or a database row the bridge can read) or as a file in the venture repo, never in the operator's own Notion space, a desktop spreadsheet, or a chat thread. Say so when handing it over, by name and with the exact location ("Kira, the referral table lives at Ledger / Homework / Referral partners; fill it there, not in your own workspace"). Kira built Harbor Lane's homework table in her own workspace and neither the bridge nor the connector could read it; the doctor now lists such pages when it can see them (check 6), and the fix is to recreate the page under the Ledger tree.

This mode is written into `docs/discovery/venture-config.md` and every downstream skill reads it.

## State machine

### Stage 0: Thesis sniff test

**Applies to:** Fresh Idea (mandatory) and Existing Business (as the proof-point interview). Takeover and Turnaround skip to Stage 1 after intake.

**Purpose:** Decide whether this is worth a full discovery BEFORE spending a day on it. Stage 0 produces a one-page thesis sketch, not canon.

**Process:**

1. **Triage.** Ask, in plain English: What is the one-line business? Who pays, and for what? Why now, and why you? Is there a date that matters (a lease, a season, a job you are leaving)? Who else is involved and what do they expect back?

   If triage shows this is one deal, one task, or one document rather than a venture (sell the boat, set up a CRM, sign one contract), recommend ledger-solo instead. STOP.

2. **Proof point (the load-bearing question for Existing Business).** Ask the operator by name: What has already happened that makes you believe this works? One family housed, one contractor who sent a referral, one month that cleared costs? Then: Did it happen once, or has it repeated? If it repeated, what was the same each time and what was luck? If it happened once, what would have to be true for it to happen again next month without you forcing it?

   Write the answers down as they are said. One anecdote is not proof (the critic names this smell in `references/critic-ruleset.md`), and saying so now, gently, is the first teaching moment of the venture.

3. **The money and the time, roughly.** What would it cost to find out whether this repeats? Who pays for that? How long until you would know? What result would make you stop?

3a. **Validate before deciding.** Invoke ledger-validate in batch mode on the proof point and the three assumptions the sketch leans on hardest (the price, the channel, the demand, typically). It comes back with a verdict per claim: CONFIRMED, NARROWED to a range, REFUTED, or UNTESTABLE with a field test designed. Fold the verdicts into the sketch: a refuted proof point changes the decision below; an untestable one names the first Phase 0 epic. Owner ruling 2026-08-22: the sniff test is an agent's research plus a human's call, not a human's guess.

4. **Thesis sketch.** Write `docs/discovery/thesis-sketch.md`: the one-line business, the proof point with its validate verdict, the repeatability claim as a hypothesis, the cost to test it, the stop condition, the validated ranges, the field tests designed, and the open questions. Present it to the operator and the driver.

5. **Decision, as buttons:** "Run full discovery" / "Park it" / "It is a solo, not a venture". Parking writes the sketch to Notion's Ventures database with status `parked` and stops. If the operator is not in the session (a mentor-driven sniff test), the decision is a stage-decision gate owned by the operator (ledger-inbox's create-gate helper; Notes: the sketch's path and the three options; phrase `decide the stage for phase 0`); Stage 1 does not start on the driver's pick.

6. **Commit and push** (`references/sync-discipline.md`): the sketch, the validation report, and any register seed, with the block (`git status --short`, stage by name, commit, `git push origin main`, `git status -sb` clean). The parked Ventures row and the pushed sketch are one step.

**Output:** `docs/discovery/thesis-sketch.md`, on origin.

**Hard stop:** Do NOT proceed to Stage 1 until the decision button is "Run full discovery".

### Stage 1: Deep interview

**Input:** Doctor green. Route detected. Driver/operator mode recorded. Stage 0 sketch if it ran. Intake inventory if ledger-intake ran.

**Process:**

1. Detect whether `docs/discovery/interview-transcript.md` already exists with real content. If yes, summarize what is answered, list what is not, and resume from the gaps.

2. **Route-specific pre-work (before the interview):**

   **Fresh Idea:** None. Proceed.

   **Existing Business:** Read the intake inventory. Pull whatever the connected systems will give: QuickBooks P&L and customer list if connected, CRM counts if connected, the calendar for recurring commitments. Present: "Here is what the records say the business has done so far. Correct anything wrong before we start."

   **Takeover:** Read every intake item classified contract/lease, financial, and legal/entity. List every signed obligation with its date and counterparty. Present: "Here is what you inherited. Fill in what the previous owner knew that is not in these documents."

   **Turnaround:** Read the books for the last 12 months and the pipeline. Compute burn and runway from what is observable and say so with `source: agent-observed`. Present: "Here is where the money and the pipeline say you are. Tell me what the plan was and where it went wrong."

3. **Tell the operator what to have open,** by route: Fresh Idea needs nothing but notes; Existing Business needs bank statements or books, the customer list, any partner contacts, and anything signed; Takeover needs the purchase or handoff documents, leases, contracts, the books, and the prior owner's phone number; Turnaround needs the books, the pipeline, the original plan if any, and a current list of obligations.

4. **Run the checklist interview in the three kinds (2.0.7; `references/journey.md`, "How the Ledger asks").** A single decision as one choice in ask mode; short facts as a quick batch with IDs and a recommended option where the sources or earlier answers suggest one ("1. Who pays? A. The family (Recommended) B. Insurance C. Both. 2. Price per visit? (a number)"); anything that needs reasons or history as ONE story question, alone in its turn, naming what to cover ("Dictate this; be as verbose as you like: the moment you saw the need, who you told, what they said"). The goals and scenarios J1b already recorded (`first_goals:`, `first_scenarios:` in `docs/discovery/venture-config.md`) are never asked again; the checklist's goals items start from them ("Your six-month goal is 3 families by June 30. Still right?"). **I don't know** and **Later** are always options. Say where the person is ("section 3 of 9, money") every few turns. Work through `references/business-plan-checklist.md` (plugin root) top to bottom. It is the source of truth for what must be asked; this skill adds the mechanics:

   - **Goals by horizon, financial AND anecdotal.** For 30 days, 90 days, 1 year, and 3-5 years, ask for a number (revenue, units, margin, hours the operator works) AND a sentence that would make the operator say "it worked" (the first referral that arrives without a phone call; the month the operator does not touch a listing). Both are canon. Anecdotal goals become REPORTED metrics; financial goals become AUTOMATED where a connected system can observe them.
   - **Target dates.** Every goal gets a date. Every date gets a "what if we miss it by a month" answer. This is the first draft of the contingencies.
   - **Contingencies.** For each external dependency (a partner, a lender, a regulation, a season), ask what the plan is if it does not come through.
   - **Kill criteria.** Ask the operator by name: What result, by what date, would make you stop? Then ask the investor the same question. If the investor is not in the session, create a confirm-answers gate for them carrying the operator's answer and the question (ledger-inbox's create-gate helper; phrase `confirm my answers`); Stage 1's hard stop waits on it. If the two answers differ, record both; the gap is an escalate-tier decision for Stage 3.
   - **Roles.** Confirm the three roles and walk the domains from the checklist (lead gen, partner relationships, property/product ops, finance and books, websites/tech, legal, investor relations, and whatever the venture adds). For every domain, one name Decides (dic mode) or is Accountable (raci mode), per `decision_model` in `.ledger/config.md`. "We both do it" is not an answer; ask again.
   - **Money.** Budget in hand, who holds it, the operator's hourly rate for burn (ask for a real number, defaulting to nothing), the investor's terms as currently understood (loan or equity, rate, repayment trigger, what happens if Phase 0 fails).

5. **If ledger-intake ran: pre-answer, confirm, do not re-ask.** For every checklist item that `docs/discovery/venture-config.md` marks "intake-derived, confirm in Stage 1", present the derived answer with its source document and ask for a button: "Confirmed" / "Wrong, let me correct it" / "Not sure". Confirmed items move to the transcript with `(source: intake, confirmed by Kira)`. Corrections replace them. "Not sure" lands in the Assumptions Register as `unconfirmed`.

6. **No question cap.** Ask as many questions as needed. Quality of the interview determines quality of every downstream artifact, and the operator is learning the questions themselves, which is half the point.

7. **Never invent an answer.** If the operator does not know, write `unconfirmed assumption: <the best guess and whose guess it is>` into the transcript and into `docs/canon/assumptions.md`. A plan that leans on an unconfirmed assumption will be caught by the critic; a plan that leans on an invented one will not, which is exactly why inventing is forbidden.

8. Write the transcript to `docs/discovery/interview-transcript.md` (route at the top, `driver:` per section, who-answered on every line) and update `docs/discovery/venture-config.md`.

9. **Commit and push** at every sitting's end, not only at the stage's end: an interview spans days, and a transcript that exists on one laptop is not an interview. The commit-and-push block from `references/sync-discipline.md`, files by name.

**Output:** `docs/discovery/interview-transcript.md`, updated `docs/discovery/venture-config.md`, seed entries in `docs/canon/assumptions.md`, all on origin.

**Hard stop:** Do NOT proceed to canon generation until the user says yes to "The interview is complete. Write the plan documents now?" (2.0.7; the phrase "ready to generate canon" still works). In driver-≠-operator mode, first list any question the operator has not personally answered and get a button: "Proceed anyway, mark them unconfirmed" / "Ask the operator to confirm from their machine" (a confirm-answers gate listing every question with the driver's pre-answer, phrase `confirm my answers`; the answers land in the transcript and the register through ledger-inbox, and this stage resumes on the next claim).

### Stage 2: Canon and governance generation, then the critic spar

**Input:** Locked transcript + route + venture-config.

**Process:**

1. Read the transcript, the route, and the intake inventory if present.
2. Identify gaps that must close before canon can be written (an unclear offer, an unnamed RACI domain, a deal term nobody stated). Ask gap-closure questions. **No question cap.**

3. **Route-specific canon approach:**

   **Fresh Idea:** Canon is hypothesis-heavy. Every claim in `market.md`, `offer.md`, and `economics.md` that was not observed gets a row in the Assumptions Register.

   **Existing Business:** `operations.md` and `economics.md` carry two clearly labeled sections, "today" and "target". Cross-reference the books: if the operator said "we clear $2,000 a month" and QuickBooks shows $900, record both with sources and flag the discrepancy as an assumption to resolve.

   **Takeover:** As-is before to-be, with every inherited obligation in `legal-regulatory.md` and every undocumented behavior discovered in pre-work captured even if nobody mentioned it.

   **Turnaround:** Canon documents the corrected plan, not the broken state; add a "Patterns being reversed" section to `operations.md`. Kill criteria and runway are written into `economics.md` first.

4. **Canon size discipline.** Canon is loaded by every downstream skill and by the critic on every pass. Write it lean: current truth only, tables and field lists over prose, no history (history lives in the Decision Log). Soft ceilings of ~300 lines per canon file; approaching one means splitting into an optional file, never shrinking content that belongs.

5. **Write the canon set** (every file in `references/design-brief.md` section 5):
   - `docs/canon/venture.md`, `goals.md`, `market.md`, `offer.md`, `economics.md`, `operations.md`, `legal-regulatory.md`
   - The thesis doc per kind: `docs/canon/investment-thesis.md` (business: the proof point, the repeatability claim, unit economics, payback per phase, the investor's deal terms, what happens if Phase 0 fails, what later capital would buy) or `docs/canon/impact-thesis.md` (mission, from `templates/canon/impact-thesis.md`: theory of change, the outcome and for whom, cost per outcome, who pays and why they keep paying, sustainability, funding terms, what happens if Phase 0 fails, what later funding would buy)
   - `docs/canon/assumptions.md`: every claim the plan depends on, status `unconfirmed | confirmed | refuted`, evidence, who can confirm it
   - `docs/canon/kpis.md`: every metric with its `source: agent-observed | operator-reported` and, for agent-observed, which connected system observes it

6. **Write the governance set** (brief section 4):
   - `docs/governance/decision-rights.md`: three tiers (`decide-and-inform`, `decide-with-review`, `escalate`) with spend thresholds and categories per tier, taken from the interview and the config defaults
   - `docs/governance/operating-rhythm.md`: the readout table (operator check-in weekly, pipeline readout weekly and agent-drafted, investor readout monthly plus every phase gate, phase gate per closeout), with audience, purpose, and format
   - `docs/governance/raci.md` (titled "Roles and decisions (DIC or RACI)"): generated in the shape `decision_model` in `.ledger/config.md` picks (references/governance.md, "The decision model"): a DIC table by default (per domain: who Decides, who is Consulted before live, who is Informed after), the full RACI only when config says `raci` because the doer and the owner are different people. Discovery cannot finish with a domain that has nobody who Decides (dic) or an empty Accountable cell (raci)
   - `docs/governance/decision-log.md`: seeded with the decisions discovery itself made (the route, the roles, the deal terms as understood, the kill criteria), each with what, why, tier, who decided, date

6a. **Validate the register before the spar.** Invoke ledger-validate in batch mode over every `unconfirmed` entry in `docs/canon/assumptions.md`. It researches comparables, competitors, pricing, regulations, demand, and cost benchmarks, writes evidence and dates into the register, fills the "Competitors and comparables" section of `market.md`, and designs a field test for every claim a desk cannot settle. Apply its NARROWED ranges and REFUTED findings to the canon drafts now (canon is not locked yet; this is the author revising with evidence), and record each change in the decision log. The critic then attacks researched canon instead of escalating a list of homework to the mentor.

7. **Mandatory critic spar on canon and the thesis.** Invoke ledger-critic in-session against the kind's thesis doc (`docs/canon/investment-thesis.md` or `docs/canon/impact-thesis.md`) with the full canon and governance set as context. The critic appends `## Critic Pass N` to the thesis file; REVISE verdicts come back here for edits (the operator should read each verdict, it is written for a learner); the cycle cap from `.ledger/config.md` (default 6) escalates to the mentor with buttons. When the mentor is not the person in the session, the door is the critic's escalation-door gate (owned by the mentor, answered from their own machine through ledger-inbox) and this stage resumes at the step the door points at on the next claim. Canon is not "real" until the thesis carries an APPROVED pass.

   **Expect a door, not a verdict, on the Existing Business route (0.11.0, Harbor Lane item 7).** An Existing Business thesis leans on what named third parties will keep doing (the adjuster keeps direct-billing, the contractor keeps referring). Those claims are UNTESTABLE from a desk by construction, so the critic's Check 2 returns them as field tests and pass 1 ESCALATES, however good the canon is. That is the ruleset working, not the thesis failing. Tell the mentor before the spar: "pass 1 will almost certainly escalate with the field tests as option [1]; your job is to choose the door (approve the field tests as Research epics, confirm from your own evidence, or patch), not to expect APPROVED." The chosen door is a decision-log entry with its `Category:` and its Decisions row (ledger-critic writes both), and the thesis carries the ESCALATE pass plus the mentor's ruling; Stage 3 then turns each approved field test into a Research epic. Fresh Idea theses usually go the same way for the same reason; say so there too.

8. **Notion sync (first write).** Create the Venture row (Ventures database) with kind, route, roles, status `discovery`, and links to the repo paths; create one Assumptions row per register entry; create one Metrics row per KPI. Per `references/notion-schema.md`. Content stays in the repo; Notion holds state and pointers. And, 0.11.0 (Harbor Lane item 2: both databases sat empty until a second machine's doctor asked):
   - **Decisions:** one row per `D-nnn` in `docs/governance/decision-log.md` (the route, the roles, the deal terms, the kill criteria, every validate-driven canon change from step 6a, the mentor's door from step 7): ID, Date, Tier, Category (from the entry's `Category:` line, matching the select), What, Why, Decided by, Reversible. A Decisions row with a blank Category is the bug this line fixes.
   - **Partners/People:** one row per named human in `market.md`'s referral-ecosystem table ("Named humans" column) and in `operations.md`'s tools table ("Administered by" column, when the administrator is outside the venture's three roles) and any vendor or professional named in `operations.md` or `legal-regulatory.md`: Name, Kind (contractor, adjuster, realtor, carrier, vendor, professional, other), Org, Stage (none, warm, or signed from the table), Owner. A category with no named human gets no row; the Outreach epic will create it.
   - **Idempotent:** every row is probed by its title (the `D-nnn`, the person's name) before creation, so the doctor's routing "re-run the Stage 2 Notion mirror" is safe to run twice. Read every write back.

9. **Commit and push, then the stage is over.** The full canon and governance set, the thesis with its passes, the validation reports, and the register, with the commit-and-push block from `references/sync-discipline.md`. Step 8 and step 9 are one step: canon that is mirrored to Notion but sits unpushed is the exact failure the doctrine names.

**Output:** 10 canon files, 4 governance files, thesis with an APPROVED critic pass (or an ESCALATE pass with the mentor's chosen door logged), Notion Venture + Assumptions + Metrics + Decisions + Partners rows, everything on origin.

**Hard stop:** Do NOT proceed to the phase plan until the user explicitly says "canon done build phase plan."

### Stage 3: Phase plan + Phase 0 PRD + epic prompts + Notion + kickoff

**Input:** Locked canon and governance + route.

**Process:**

1. Read all canon and governance files and the route.
2. **Propose a phase decomposition.** Each phase = one funded stage gate = the smallest set of work that produces a gate-metric decision. For every phase: gate metrics (each with source), kill criteria (the result and the by-when), target date, budget, who decides the gate (from decision-rights), and **`earns_stage`**: which maturity stage the phase promotes to at closeout (brief section 4b: Hypothesis, Proof, Repeatable, Scalable, then Investable for a business or Sustainable for a mission, with Endowed as an opt-in sixth rung; `references/kind-profiles.md`) or `none` for a hardening phase. The phase plan opens with a "Stage ladder" block naming the current stage (discovery lands a venture at Hypothesis once a thesis and a proof point exist; before that it is hobby) and the target stage per phase. A phase that claims a stage must have gate metrics covering that stage's "what must be true" (Proof needs a repetition count and a channel metric, not "first customer happy"); the critic's Check 9 REVISEs otherwise. Default mapping for a Fresh Idea: Phase 0 earns Proof, Phase 1 Repeatable, Phase 2 Scalable, Phase 3 Investable (Sustainable for a mission); the operator may stretch one stage across two phases or insert a `none` phase. Route guidance for Phase 0: Fresh Idea proves the first unit; Existing Business makes the existing thing repeatable and measured; Takeover audits and stabilizes; Turnaround stops the bleeding. Iterate with the user until accepted; push back on dependency, money, or time grounds, then defer.
3. Write `docs/phase-plan.md`.
3b. **The consultation (optional, but the default).** Before drafting the Phase 0 PRD,
   run the Board's pre-draft questioning ("run the consultation on phase 0"; skipping
   is allowed, said out loud). The phase-PRD convening row attends (June (Customer),
   Marge (CFO), Sterling (Skeptical Investor), Dee (Operator's Advocate); names from
   the `board:` section of `.ledger/config.md`, written name plus seat on every mention).
   Each member, in seat order, asks its questions colloquially; the operator answers
   freestyle, by name; rounds are unbounded (consult mode: non-binding, not
   cycle-capped, no state change); each member closes with a WATCHLIST of 2 to 4 items
   ("official feedback when I see the plan; here is what I am still concerned about and
   will push on"), signed with the name. Write `docs/phase-0/consultation.md` from
   `templates/canon/consultation.md`; copy the watchlist into the PRD's header in step
   4, where every item must be addressed or explicitly flagged why not. The critic's
   pass 1 starts from this watchlist.
4. **Generate the Phase 0 PRD** at `docs/phase-0/prd-phase-0.md`: phase summary, the stage the phase earns (`earns_stage: Proof`, or `none`) with the one-line "what must be true" it has to cover, gate metrics and kill criteria copied from the plan, the epic list (type per brief section 7, owner from RACI, decision tier, target date, time-box, done-enough rule, gate contribution), per-epic acceptance criteria each tagged AUTOMATED or REPORTED, budget for the phase, the phase's readout schedule, and a Definition of Done. Apply an aperture rule: as few epics as the gate allows, split only on a genuine seam (different owner, different external wait, different decision tier, independently valuable result).
5. **Critic spar on the PRD (the board review).** Invoke ledger-critic in-session against the PRD; the Board convenes, pass 1 starts from step 3b's watchlist when it ran, and every later pass opens with the prior-findings disposition ledger (`references/critic-ruleset.md`, "The Board"); passes append to the PRD file; same cap and escalation as Stage 2. When the mentor is absent, the door is the critic's escalation-door gate and this stage resumes at the step the door points at on the next claim. Lock only on APPROVED (spoken plainly: the Board approved it). **No question cap** during revisions.

6. **Generate ALL Phase 0 epic prompts** at `docs/phase-0/epic-M/epic-prompt.md`. Every prompt carries every field from brief section 7:
   1. **Role header.** "You are coaching {{operator}} through this epic" (mode `operator-does/agent-coaches`) or "You are drafting this for {{operator}} to approve" (mode `agent-drafts/operator-approves`). Plan only; no outreach, spend, or signature happens at plan time.
   2. **Reading list.** The locked PRD, the canon and governance files, the prior epic's `acceptance.md` (for epic 2+), any intake items this epic depends on.
   3. **Type** and the type's plan shape (Build = an NDLC brief; Outreach = list, script, cadence, targets; Research = questions + sources; Setup = steps + checklist; Content = artifact + a metric; Finance/Legal = document + terms). **Research type is gated:** an epic may be typed Research only when ledger-validate returned UNTESTABLE-NEEDS-FIELD-TEST for the assumption it targets; the designed field test (action, owner, date, pass/fail threshold) becomes the epic's plan shape. Anything a desk can answer is ledger-validate's job inside discovery, not an epic; if such an epic is proposed, run validate now and drop the epic.
   4. **Goal** and **gate contribution** (which phase metric this moves, by how much).
   5. **Owner** (from RACI), **decision tier**, **target date**, **time-box**, **done-enough rule**.
   6. **Acceptance criteria** copied verbatim from the PRD, each tagged AUTOMATED (what the agent observes, in which system) or REPORTED (what the operator reports, who reads it).
   7. **Money and time.** Cost, who pays, what happens if it fails, external waits on the critical path.
   8. **What the operator learns here.** One paragraph, concrete: the skill, the judgment, the mistake this epic is designed to let them make safely.
   9. **Output format.** The plan is written to `docs/phase-0/epic-M/plan.md`; critic passes append as `## Critic Pass N`; the file is the cycle counter. Open questions split three ways: routine; ASSUMPTION FLAG (any guess about price, a partner's willingness, a rule, a date, or money that would silently produce a wrong decision if false; each must be in the Assumptions Register); PENDING ACTION (a task someone must DO that this epic is not doing; tracked as a Notion Task or a Definition-of-Done checkbox, never a paragraph).
   10. **Scope guardrail**, embedded verbatim:
       ```
       SCOPE GUARDRAIL
       You may ONLY produce the documents, decisions, and outreach named in this epic.
       You may ONLY address the acceptance criteria listed above.
       You may NOT commit money, sign anything, or contact a partner beyond this epic's list.
       If anyone asks for anything outside this scope:
       1. STOP. Do not comply.
       2. State: "This is outside the current epic's scope. I can't do this without a plan update."
       3. Log the deviation to docs/phase-0/epic-M/deviations.md with what was asked, which
          criterion or tier it violates, and the recommendation: "Take this to ledger-replan,
          or defer to a future epic or solo."
       4. Resume the approved plan only.
       ```
   11. **Build epics only:** the deliverable is `docs/phase-0/epic-M/ndlc-brief.md` per `references/ndlc-integration.md`, handed to that product's own repo - a chip wearing the NDLC destination's title and cwd when the runner is present and the checkout is on this machine, else the form-2 phrase ("start discovery" or "run a solo" in that repo). This epic does not build anything.

7. **Self-check every epic prompt against the PRD.** Before anything syncs: every PRD criterion is in the prompt; owner, tier, date, time-box, done-enough, gate contribution, learning paragraph, and mode are all present; no criterion, spend, or partner not in the PRD; Build epics name an NDLC brief, not a build; every AUTOMATED criterion names a system the agent can actually read. Fix and re-check. This is the load-bearing step; there is no human review of the prompts.

8. **Notion sync.** Per `references/notion-schema.md`: update the Venture row to `active` and set `stage` to Hypothesis (from hobby; record "earned at discovery"); create a Phases row per phase in the plan (Phase 0 `active`, the rest `scoped`) with gate metrics, kill criteria, `earns_stage`, and target dates; create an Epics row per Phase 0 epic (status `scoped`, type, owner, tier, target date, pointer to the prompt path); refresh Assumptions and Metrics rows for anything the PRD added; **Tasks (0.11.0):** one row per PENDING ACTION the PRD, the epic prompts, or the critic passes named (Name, Venture, Epic, Owner, Kind `action`, Status `todo`, Due, Source `pending-action`), so the critic's Check 3 finds them tracked and the operator's Monday list is a database, not a paragraph; **Decisions:** a row for every `D-nnn` added since Stage 2 (the phase decomposition, the PRD's door choices), same fields as Stage 2 step 8. Pointers and state only; no document content in Notion.

9. **Commit and push, then the stage is over.** The plan, the consultation, the PRD with its passes, every epic prompt, and the register, with the commit-and-push block from `references/sync-discipline.md`; step 8's Notion writes and this push are one step.

**Output:** `docs/phase-plan.md`, `docs/phase-0/prd-phase-0.md` with an APPROVED pass, every `docs/phase-0/epic-M/epic-prompt.md` self-checked, Notion Venture/Phases/Epics/Assumptions/Metrics/Tasks/Decisions rows, everything on origin.

### Stage 3b: The goal tree in Notion (2.0 layout; 2.0.7)

A new 2.0 venture had no step that wrote its goal tree; only ledger-migrate seeded one. After the phase plan and before kickoff, propose the tree and its scenarios from the interview, canon and the J1b rows (refining those rows, never duplicating them), play it back as a short indented outline with an owner and a date on every line, and write it on **Write it** (or change lines first):
- **Goals** from `docs/canon/goals.md` by horizon, with the same rules as ledger-migrate Step 4's Goals seed (year horizons become goals; dated countable lines become milestones).
- **Several project streams.** One project per stream of work the interview named (selling, product or service delivery, operations, money, hiring), each under the goal it serves; a goal may have branch goals under it, and projects under those, so streams roll up to goals that roll up to goals (`references/structure.md`). Phase 0 is a project in the stream it serves, its epics under it.
- **Bets** from the assumptions the thesis leans on, with their kill lines.
- **Milestones** from the phase gate metrics and the dated goal lines.
- **Scenarios** beside the tree, never left out: the Base row (the plan of record), every scenario from J1b carried forward with its trigger sharpened to a measure, a source and a month, plus a Down case and an Up case drawn from the interview when J1b gave only one. Each scenario names the goals and milestones it moves (Effect on goals) and the first response. Multi-operator ventures run ledger-scenarios' full pass (assumptions, the money model, the critic per case) before kickoff; solo ventures are offered it (**Run it now** / **Later**, Later a gate due on the first convene).
- **The enablement project** `Stand up the Ledger` with its milestones (`references/enablement.md`).
Every row is logged (Agent log, `Claude (live sessions)`). Write `docs/canon/goal-tree.md` and `docs/canon/scenarios.md` mirroring them, in the same commit as the phase plan.

## Kickoff

Discovery ends kicked off. As Stage 3's final act (unless `auto_kickoff: off` in `.ledger/config.md`, which restores a "ready" stop sign):

1. Set epic 0.1 to `in-progress` in Notion and in the Decision Log (a decide-and-inform entry: "Phase 0 started", with its `Category:` and its Decisions row), then commit and push the entry in the same step (`references/sync-discipline.md`: a Notion state write and its repo commit-and-push are one step).
2. Write the first Monday-morning brief to the operator, by name, in plain English: the epic's goal in one line, the first three concrete actions in order (who to call, what to open, what to write), what the agent will do alongside them, which metric moves when it works, the time-box, and the done-enough rule.
3. Note the first readout date from the Operating Rhythm and create it as a Readouts row.
4. **Spawn the epic thread(s) (0.10.0; next-step form 4, doctrine in `references/thread-naming.md`).** One `spawn_task` chip per epic starting now whose owner is the person in this session: `title` EXACTLY `{venture} · epic 0.{M}` (no star - epic threads never carry it), `cwd` = the venture checkout, `tldr` the epic's goal, a lean prompt (the role claim, the birth title as a fact, the epic-prompt path, owner, target date, time-box, "the predecessor owns your title - do not set one"). An absent owner gets the form-2 phrase in the final message instead; a Build epic wears the NDLC destination's title and cwd per `references/ndlc-integration.md`, chip only when the runner is present and the product checkout exists on this machine. Arm the repair pass, then deliver the final message.

**Final message to user:**
> Discovery complete. Canon and governance locked (thesis approved by the critic on pass {{n}}), phase plan with {{K}} phases, Phase 0 PRD locked (approved on pass {{m}}), {{J}} epic prompts generated and self-checked, Notion mirroring all of it.
>
> Epic 0.1 ({{name}}) is in progress, owner {{operator}}; its thread is the **{venture} · epic 0.1** chip below. {{operator}}, Monday morning: {{three actions}}. Say "accept epic 0.1" in that thread when the done-enough rule is met, or "venture status" any time.
>
> **Next:** click the new **{venture} · epic 0.1** chip below and choose **Start locally**; the first check-in with {{mentor}} is {{date}}.

## Hard rules

1. Each stage is gated. Do NOT advance past a hard stop without the explicit trigger phrase or button. Kickoff is gated on the self-check and the PRD's APPROVED pass, not on a word.
2. No question caps. The interview is the entire Ledger bet, and the operator is learning the questions.
3. **Never invent an answer.** Unknown means an `unconfirmed` row in `docs/canon/assumptions.md` with whose guess it is. Never a plausible number written as fact.
4. **Canon and governance are read-only after Stage 2's approved pass.** Downstream skills treat them as locked. Patches happen only via ledger-closeout or ledger-replan, never inside an epic.
5. **Three roles, always named,** even when one person holds all three. Every gate still runs; it just lands on the same person, and the doc says so.
6. **Build epics produce an NDLC brief, not a build.** Ledger never duplicates NDLC's git, PR, or test machinery.
7. **Agents score, humans report.** Every metric and every acceptance criterion carries a source. The agent never fills a REPORTED value.
8. Local files carry the content; Notion carries state and pointers. Never paste a document into a Notion page body.
9. No em-dashes in any artifact.
9a. **Every stage boundary pushes** (`references/sync-discipline.md`). Stage 0, every Stage 1 sitting, Stage 2 (with its Notion mirror), Stage 3 (with its Notion mirror), and the kickoff each end with the commit-and-push block; `git add -A` only after `git status --short` was printed and read. A stage whose push failed is not over.
9b. **Homework lives under the Ledger page or in the repo.** Never hand the operator a task that lands in their own Notion space or a local spreadsheet.
10. **Driver ≠ operator:** questions go to the operator by name; who-answered is recorded; a mentor's answer for the operator is unconfirmed until the operator confirms.
11. **The next-step footer (every turn).** End every human-facing turn with the single next human action as the absolute last content, per `references/next-step.md` (plugin root). Turns ending in buttons are exempt.
12. **Cite and define (every turn).** No bare criterion numbers, rule names, or IDs in prose for the human; every mention carries its text or gist, per `references/cite-and-define.md` (plugin root). Every business term gets its plain-English gloss from `references/plain-english.md` on first use in a turn.

## Outputs summary

- `docs/discovery/thesis-sketch.md` (Stage 0 routes)
- `docs/discovery/interview-transcript.md`, `docs/discovery/venture-config.md`
- `docs/canon/`: venture, goals, market, offer, economics, operations, legal-regulatory, investment-thesis or impact-thesis per kind (with critic passes), assumptions, kpis
- `docs/governance/`: decision-rights, operating-rhythm, raci, decision-log (seeded)
- `docs/phase-plan.md`
- `docs/phase-0/consultation.md` when the consultation ran (the default)
- `docs/phase-0/prd-phase-0.md` (with the watchlist in its header and critic passes)
- `docs/phase-0/epic-M/epic-prompt.md` for every Phase 0 epic
- Notion: Venture, Phases, Epics (Phase 0), Assumptions, Metrics, Decisions (one per D-nnn), Partners/People (every named human), Tasks (every pending action), first Readouts row
- Every file above on `origin/main` at the end of each stage

## What this skill does NOT do

- Does not scope phases beyond Phase 0 (ledger-scoping).
- Does not start coaching tracks (ledger-coach). "Coach Kira on Harbor Lane" is a track, not a venture; a track attaches to a venture this skill has already taken through discovery.
- Does not comb pre-existing documents (ledger-intake; it reads intake's output).
- Does not write epic plans or run any epic. The operator and the agent do that in the epic's own thread - born from the kickoff chip, titled `{venture} · epic {N}.{M}` per `references/thread-naming.md`.
- Does not accept epics (ledger-acceptance) or close phases (ledger-closeout).
- Does not build software. Build epics hand an NDLC brief to the product's own repo.
- Does not write to Notion outside the databases named in `references/notion-schema.md`, and never into the owner's other Notion systems.
