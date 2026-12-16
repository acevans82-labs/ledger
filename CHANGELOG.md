# Changelog

Every version, every decision. Same rule as NDLC: no silent bumps.

## 2.0.7 - 2026-12-15 - The Ledger leads; fixes from the full doctor run

Pulling this is safe and changes nothing about a 1.x venture. Avery's ruling 2026-12-15: the
Ledger is agent-first. People sit back; the Ledger onboards them, asks what they have, gets
it, asks what changed, interviews the gaps and steps them through planning. Plan:
`docs/ledger-2.0.7-plan.md`.

1. **The journey** (`references/journey.md`): one map from install to running (J0 to J11).
   Where a person is in it is read from the venture, never stored. At session start the
   Ledger offers the next step with Start now / Later; Later becomes a gate row that comes
   back. The next-step footer during onboarding is a button, not a phrase to type.
2. **Context first** (ledger-discovery): before the route, "What do you already have?" (a
   business plan, council runs, a client list, books, contacts, project plans, recordings,
   or just an idea), then where each one is, then intake reads them, plays them back with
   citations, asks what has changed since the newest one, and the interview asks only the
   gaps. Intake gains the plan, council and contacts classes. Setup now always hands to
   discovery.
3. **The migration interview** (ledger-migrate Step 4b): after the seeds, each question with
   Later, helpers last: other operators (name, role, email, GitHub login), the 2.0
   choices, decision rights with a proposed decider per row, the goal tree (a six-month and a
   three-year goal asked for when missing), one or two tangible six-month scenarios, the
   council tether, connectors and contacts, the first convene date, then helpers. The migration decision is mirrored to a Decisions
   row.
4. **Connectors are offered** as one multi-select, skipped for just an idea (setup item 14).
   Solo ventures are still asked their convene day. Setup asks the person's own name, never
   taking it from git or the machine.
5. **The second person's path** walks the journey from their seat instead of handing them a
   phrase.
6. **Profile first** (`references/journey.md` J0b): right after the name, one multiple-choice
   batch on stage, years running, people, revenue and anything unusual, so the Ledger never
   talks to an established business as if it were an idea. It sets the route, the voice,
   what is asked for first, and spend tiers scaled to revenue.
7. **Three kinds of question** ("How the Ledger asks"): one choice in ask mode with the
   recommended option first; a quick batch of quick-hit questions with IDs, answered by
   dictation in one reply ("1A, 2C, 3: Dana"); a story question, alone, asking the person to
   dictate at length and listing what to cover. Later, with its date, ends every turn that
   asks anything; defaults are a lettered option, never a word to type.
8. **First goals and scenarios in onboarding** (J1b): every person gives a six-month goal, a
   three-year goal and at least one tangible scenario for the next six months (two
   recommended: one that hurts, one that helps), each with its sign, month and first move.
   Written as Goals and Scenarios rows on yes; discovery and ledger-scenarios refine them and
   never ask again.
9. **The goal tree on new ventures** (ledger-discovery Stage 3b): before kickoff, goals by
   horizon, several project streams rolling up through branch goals, bets, milestones, the
   scenarios (Base, the J1b cases sharpened, Up and Down), and the enablement project.
10. **Stand up the Ledger** (`references/enablement.md`): every venture gets an enablement
    project with weekly milestones; helpers come last, one a week, each explained in two
    sentences when its week comes.
11. **Fixes from the 2.0.6 full doctor run on the Harbor Lane copy:** setup item 16 adds Epics
    `Needs human` and `Escalation reason` and offers to convert epics stuck in `escalated`
    (removed in 0.12.0; one had waited 43 days with no gate, invisible to the inbox and the
    watchdog); the doctor flags state values the schema does not list; the Watchdog helper row
    matches by prefix; Readouts gains coaching-check-in and observer; readouts are owed from
    Phase 0 kickoff, not setup; a `crm:` choice that contradicts the connected systems is
    flagged; a machine with no registry is told so and offered one.

## 2.0.6 - 2026-12-15 - Found by the live Notion test of 2.0.5

Pulling this is safe and changes nothing about a 1.x venture. Tested on the Harbor Lane copy
in Avery's Notion test area: the doctor's fix added `convene-prep` to Readouts, a convene prep
row and a signed question comment were written and logged, and the links were opened in
Chrome.

1. **The signature links the helper's name.** A bare register URL showed as a long line of
   plain text. The helper's name is now a page mention of its register row (a markdown link
   where mentions are not supported). `<mention-page>` shows raw in comments; never use it.
2. **`cite` copies the comment link Notion returns.** A hand-typed discussion id in a Source
   link dropped characters. Links are copied from the read, or built by code, never typed.
3. **Readouts names corrected.** Harbor Lane's Readouts uses `Kind` and `State`; later setups
   use `Readout` and `Status`. Writers use whichever the database has (2.0.5's note was wrong).

## 2.0.5 - 2026-12-15 - Convene prep's Readouts row can be written; one watchdog row per nudge

Pulling this is safe and changes nothing about a 1.x venture. Found by the second round of
simulated sessions (Paul as a second operator):

1. **`convene-prep` added to the Readouts kind select.** Convene prep wrote a Readouts row of
   kind `convene-prep`, an option no database had, so the write would fail. Setup creates
   it, migrate adds it, and the doctor adds it to a venture migrated earlier. The schema doc
   now matches setup: the select is `Readout` and the state `Status` on every venture setup
   made; a writer uses whichever names the database has.
2. **One Agent log row per watchdog nudge.** A rung that posts a comment writes one row keyed
   by that comment, with the ladder fields and the comment verbatim, not two rows repeating it.
3. The 2.0 eval fixture says `operators: multi`, matching its two operators.

## 2.0.4 - 2026-12-15 - Three citation rules made exact, found by simulated sessions

Pulling this is safe and changes nothing about a 1.x venture. Found by eight headless
simulated sessions (Kira on a 1.x venture, Paul on a 2.0 venture, no Notion attached):

1. **Source link prefers the live source.** The row that applies a reply links the thread,
   not the `hold` row that copied it. Only a later write built on an already-applied answer
   links the earlier log row.
2. **Closing a `hold` row is defined.** It appends `Closed <date>: answered ...` or
   `Closed <date>: withdrawn, <reason>` to What changed. A `hold` row with no `Closed` line
   is an open question. No new field.
3. **Source id for a repo file** with no recorder or message id: `file:<path>@<short commit>`.
4. **Every agent comment is signed** (Avery's ruling, 2026-12-15): it ends with
   `[Ledger: <helper or routine>, run by <person>'s Claude, <register row link>]`, so a
   reader sees which helper or routine posted it and whose Claude ran it. The logged comment
   id stays the test of whether a comment is an agent's; a signature can be typed by anyone.
5. **Routing sharpened** after the first run on the real router (89 of 93): ledger-validate
   leads with its trigger phrases, "pressure-test the model" goes to validate not scenarios,
   and "review my held items" goes to vault not the My Ledger check.
6. The eval fixtures list Paul as a second operator, matching the sandbox venture.

## 2.0.3 - 2026-12-15 - Every log row quotes its evidence, says who said it, and links the source

Pulling this is safe and changes nothing about a 1.x venture. Avery's rulings of 2026-12-15:

1. **Evidence is quoted.** Every Agent log row carries the words it rests on, verbatim, then
   who wrote or said them, then the reason. A number worked out from other rows names
   those rows and quotes the figures.
2. **Who said it, with how sure.** New field `Said by`: high when the source's own author
   field or a matched speaker label names the person; medium when inferred (the note's
   owner for the recorder's own microphone, a document's owner for pasted text); low when
   unknown. Medium or low never counts as a decider's yes.
3. **Source link.** New field `Source link` opens the exact source: the meeting note, the
   comment thread, the message, the row; or the earlier Agent log row that holds the words.
4. **Comments are copied into the log.** Every comment an agent posts and every reply it
   acts on is copied in full, so resolving, deleting or trashing a thread loses nothing.
   New Action `comment`.
5. **Products are swappable.** The state-store and recorder contracts gain `cite` and
   `comments`, and a short guide to adding Avoma, Fireflies, ClickUp and others. Granola,
   Notion and Attio stay the defaults.
6. Doctor check 21 adds the two fields and the option to ventures migrated earlier.
7. **Tightened after review.** Excerpts come from the transcript or the comment, never an
   AI summary; a decider's meeting yes needs a `Said by` rated high from the transcript.
   Secrets are redacted before anything is copied. Every reply an agent reads is copied
   into its question's `hold` row at once, applied or not. A log missing the new fields
   gets the same text in Evidence until the doctor adds them; no row is dropped.
8. **Checked live on a scratch copy, 2026-12-15:** a question, a reply, the forecast
   applied with the reply quoted, the extra request in the reply ignored, the thread
   resolved; the resolved thread is hidden from a normal read, still readable when asked,
   and its saved link still opens it in Notion.

## 2.0.2 - 2026-12-15 - Helpers talk in comments; every agent write is logged; DCI on any node

Pulling this is safe and changes nothing about a 1.x venture. Three changes Avery asked for
after the overnight test, and a backup before every migration.

1. **Every agent write is logged** (the model is Avery's Recall Agent Log). The Helper log is
   now the **Agent log**: one row per row or page any agent creates or changes, live or
   unattended, including every skill run in a session (logged as the register row
   `Claude (live sessions)` with the person at the keyboard). Actions gain `status`,
   `trash` and `restore`. Ventures migrated on 2.0.0 or 2.0.1 keep their Helper Log and
   `helper_log_db`; both names are read.
2. **Comments are conversations.** Helpers ask questions as `LEDGER QUESTION` comments on
   the row, mentioning the person. Answer in Notion or tell Claude ("answer my ledger
   questions"); the helper reads the reply on its next run, applies it within the DCI, logs
   it and resolves the thread. Leave a comment starting `Ledger:` on any row and your next
   session does it. Unattended runs only ask; they never act on a comment. The venture
   integration needs Read comments and Insert comments (doctor check 26b).
3. **DCI on any node.** Goals, bets, projects and milestones can each say who decides what
   for that node, so one goal can give different parts to different people. Every node has
   four decisions of its own: drop or pause, deadline change, measure change, reassign. By
   default the node's owner makes them until they hand one off. The watchdog, the helpers
   and the convene all find the decider the same way, nearest node first.
4. **Backup before migrating.** ledger-migrate tags the repo `pre-ledger-2.0` and keeps a
   private duplicate of the BDLC page before it writes anything.
5. **Housekeeping.** 148 duplicate eval files made by iCloud sync are removed and ignored.

## 2.0.1 - 2026-12-15 - Fixes from rehearsing a real migration

Pulling this is safe and, like 2.0.0, changes nothing about a 1.x venture. It fixes what
went wrong when 2.0 was run end to end on a full copy of a live venture (repo and Notion),
and builds the generic parts of Avery's own agent rules into the helpers. If you have not
migrated yet, you will migrate on this version, not 2.0.0.

Why. On 2026-12-15 the migration, the watchdog's forecast step and the meeting helper were
run by hand against a duplicate of a live 1.x venture. Each fix below is something that
run hit.

1. **Migration.** `layout: 2.0` is now written last (after the Notion seeds and the docs),
   so a crash leaves a resumable half-migrated venture instead of a broken one. Phases are
   read from `docs/phase-plan.md` (a 1.x venture may have no Phases rows in Notion). Goal
   horizons map to the Horizon field; dated goals (30 days, 90 days, a pivot check) become
   milestones. People are resolved to Notion users before any person field is written.
   Seats exist for mentors and investors on a solo venture. All ten DCI rows are seeded
   so Notion and `raci.md` match. A Watchdog row is seeded in the helper register.
2. **Schema.** Tasks `Source` gains `watchdog`, `helper` and `convene` (the watchdog's
   escalation row failed without them); Goals gains `Review`. The seven 2.0 database ids
   are config keys in the template, and `ledger_check.py` requires them.
3. **Forecast ladder.** A date-only deadline means the end of that day in the venture's
   timezone. A milestone first seen after its deadline nudges its owner in the same run
   as the escalation, so the owner always hears first. Any reply with a reason resets the
   ladder (the doctrine and the watchdog now agree).
4. **Meeting intake.** A meeting whose invite lists only the recorder is a probable
   venture meeting when the transcript names the operator: asked live, held unattended. A
   decision closes from a meeting only when each decider's yes is on a labelled speaker.
5. **Helper rules from Avery's own system** (`docs/ledger-2.0.1-governance-port.md`): a list
   of things no helper ever does; no register row, no writes; live vs unattended edit
   scope; people matched by email, then phone, then full name; duplicate checks beyond the
   source id; never overwrite with older information; log hygiene; doctor check 25 extended.
6. **Tests.** `tests/` (223 unit and consistency tests, plus install smoke tests from the
   local path, the org repo and the old `bdlc` name) and `evals/routing/` (93 routing
   cases; run with `claude plugin eval . --tag routing`). Eight bugs in
   `scripts/ledger_check.py` fixed. Generic wording replaces client names in templates.

## 2.0.0 - 2026-12-15 - BDLC is now the Ledger: one plan from a solo idea to a 100+ person organization

Pulling this is safe and changes nothing about your venture today. BDLC is renamed the
Ledger, and every skill is now `ledger-*` (the old `bdlc-*` names and phrases such as
"set up bdlc" still work for this release). Your venture keeps running exactly as on
0.12.0 until its operator says `migrate to the ledger`; the doctor offers that once per
session and never does it for you. What 2.0 adds, once migrated: an org of people and
seats, a goal tree with bets, projects and milestones that forecast their own misses,
scenarios (base, up, down), a DCI table (who decides, who is consulted, who is told),
helpers that keep the plan honest between weekly convenes, private vaults, and a tether
to the council. If the doctor says you have lost access to the plugin repo, ask Avery to
re-invite your GitHub user.

Why. The 2026-09-25 conversation that defined the vision asked for one system that holds
a venture's goals, bets, money and people from the first idea to a large organization,
kept live by its owners and by agents that check on it. Northfield (Jon, Avery and Paul) is the
first multi-operator venture and the first proof. Plan of record: `docs/ledger-2.0-plan.md`
(32 decisions agreed with Avery on 2026-12-14, plus 21 amendments from the spec critic pass
run before any building).

1. **Rename.** Plugin, skills, config paths (`.bdlc/` to `.ledger/`, `~/.claude/bdlc/` to
   `~/.claude/ledger/`). One release of compatibility: every skill and the watchdog read
   `.ledger/` first and `.bdlc/` second and run 0.12.0 behavior on a 1.x venture
   (`references/layout.md`); `bdlc-*` aliases are user-only, except `bdlc-critic` and
   `bdlc-readout`, which 0.12.0 cloud routines call by name. An install registered as
   `bdlc` keeps loading (the marketplace entry name is the install id; checked with
   `claude plugin validate`).
2. **Structure** (`references/structure.md`): seats and roles per seat, goals by horizon,
   branch goals, bets with kill lines, projects, milestones with measure, proof source and
   forecast, recorded dependencies with roll-up rules, scenarios, review state. Seven new
   databases (Seats, Goals, Milestones, Scenarios, Decision Types, Helpers, Helper Log)
   and new canon templates (`org.md`, `goal-tree.md`, `scenarios.md`, `dci.md`,
   `helper-register.md`).
3. **DCI replaces DIC and RACI** on 2.0 ventures (`references/dci.md`). More than one
   decider means all must agree; the tiers become default rows; the first multi-operator
   convene fills the table. A meeting yes counts only when every decider's yes is
   attributed in the recording.
4. **Helpers** (`references/helpers.md`, `ledger-helpers`): the register and the log
   (copied from the shape of Avery's Recall Agents and Agent Log), the confidence rule, one
   write per source, and four day-one helpers: My Ledger check, Meeting intake, Text
   digest, Convene prep. The word is configurable; never the retired one.
5. **The forecast ladder**, separate from the gate ladder (which is unchanged): nudge,
   text after 48 hours, warning 48 hours before the deadline, escalation to the
   deadline-change decider. The account watchdog runs it on 2.0 ventures only.
6. **Vaults** (`references/vaults.md`, `ledger-vault`): private repos owned by a member;
   the venture never names a vault; held items come out only through the promotion
   interview.
7. **Contracts** (`references/contracts.md`): state store (Notion), recorder (Granola),
   CRM (Attio and a Notion-built CRM). ClickUp, Avoma and Salesforce are listed, not built.
8. **Onboarding choices** (`references/onboarding.md`) in ledger-setup; solo asks none.
9. **Hosted bridge** wired as `notion_mode: hosted-bridge` for a Ledger in someone else's
   Notion workspace (Northfield in Jon's).
10. **Council tether** (`ledger-council`, council engine 1.4.0 `skills/tether`).
11. **ledger-convene, ledger-scenarios, ledger-migrate** (new skills); doctor checks 20 to
    26 and a plain "you have lost access to the repo" error; `scripts/ledger_check.py`.
12. **Conflict fixes** found by the release's skill-conflict check, several of them
    pre-existing: reporting, readout, inbox, intake, coach, setup and discovery no longer
    share trigger phrases.

Migration note. Nothing to do on pull. When a venture's operator is ready: `migrate to
the ledger` (`ledger-migrate`) shows the full plan and waits for a yes. The CLAUDE block
stamp is 2.0.0, offered only on migrated ventures.

## 0.12.0 - 2026-09-29 - gates are Notion objects, and something chases them

Every approval, vote, ruling, or confirmation owed by someone who is not in the session is
now a Notion Tasks row of kind gate: owned by that person, carrying who asked and the
phrase that answers it, pushed to their Notion mobile at once, listed as `waiting on you: N`
at every session claim (the CLAUDE block now runs the doctor's quick mode at claim), chased
by a brand-new shared BDLC watchdog on an escalation ladder (Notion bumps at 1h, 2h, 4h; a
text after 8h and daily; back to the requester after 48h; the mentor after 96h), and
answered with a phrase from that person's own machine through the new bdlc-inbox skill.
Nobody texts anybody by hand. Tasks and epics can be blocked by other tasks and epics, and
status says who is blocking whom. Any number of people, each on their own machine. After
pulling: Avery says `set up bdlc` once for the two new items (the live-database migration and
the watchdog); everyone else says `run the doctor`, accepts the CLAUDE block sync (0.12.0),
and says `add my phone number`.

Why. The first shared-venture review (Harbor Lane, 2026-09-28, with the operator's machine
finally onboarded) showed that 0.11.x had made the plumbing multi-machine safe while the
method still assumed one keyboard: acceptance parked an absent mentor in `waiting-external`
(a state for third parties), the critic set an epic to `escalated` (a state the schema does
not have), closeout had the operator relay other people's votes, the doctor was never run at
session claim, there was no per-person inbox, nobody was told it was their turn, and no
watchdog was wired. Owner decisions the same day: a gate is a Notion object with an owner
and a requester; the system chases the owner; the escalation ladder is Notion bumps, then a
text, then back to the person whose step is waiting; hourly polling only, no on-call switch
(BDLC gates are days, not minutes); a wholly separate BDLC watchdog ("two dogs": different
environment, sender, people, and goals from NDLC's); straight to main.

1. **Schema.** Tasks gains Kind (action, gate), Gate type (eleven kinds), Phrase, Requested
   by, Gate since, Answered, Snoozed until, Chase count, Blocked by (self, back-relation
   Blocks), Phase and Decision relations, Points to, Notes, the `dropped` Status option and
   new Source options; the Tasks state property keeps its live name `Status` (the API cannot
   create status-typed properties; renaming is forbidden). Epics gains Blocked by; `Needs
   human` is now a derived flag. Ventures gains Watchdog heartbeat and Watchdog note.
   Decisions Category gains the gate categories. `references/notion-schema.md` and
   `templates/notion/workspace-setup.md` agree again. New views: My inbox, Blocked.
2. **bdlc-inbox (new skill).** The create-gate helper every other skill calls (owner
   resolution by `email:` on the People line, idempotency by title, the rung-0 mention
   comment, the derived flag), the answer flow (owner equality; the decision-log entry with
   its Category and the Decisions row written twice in one step; the task closed with
   Answered; commit and push), the per-gate table (approve-epic, escalation-door,
   gate-vote, stage-decision, overrule-ruling, canon-patch, graduation, confirm-answers,
   confirm-terms, tier-decision, other), snooze, assign, "add my phone number", and the
   who-blocks-whom computation. The inbox records; the owning skill applies.
3. **Every skill with a human gate** gains the absent clause and a Reconcile on claim
   section: acceptance (the `waiting-external` misuse is retired; an absent approver is a
   gate and the epic stays in-progress), critic (`escalated` retired: in-review plus Needs
   human plus an escalation-door gate; the routine form matches), closeout (votes, stage,
   overrules, canon patches, graduation), discovery (proxied answers, the investor's kill
   criteria, the Stage 0 decision, and the onboarding rule: operator before Stage 1, mentor
   before the first spar, investor before the Phase 0 PRD spar), replan, validate, coach,
   solo, scoping (`Blocked by` from the critical path), readout.
4. **The CLAUDE block** (stamp 0.12.0) gains "Session claim" (pull, quick doctor with
   `waiting on you`, reconcile, answer your own gates here) and "Gates", and names the
   Notion server skills write through (`notion_server` in config).
5. **bdlc-doctor** checks 16 (gates owed, quick mode), 17 (gate hygiene), 18 (watchdog
   heartbeat, quick mode), 19 (onboarding coverage); check 4 verifies the server name;
   check 8 reads the machines line's plugin version.
6. **bdlc-reporting** Section J "Inbox and blockers", the snapshot's Inbox line, gate rows
   in Section B, gate ages in the health colours.
7. **bdlc-setup** items 16 (the idempotent gate-schema migration for live databases) and
   17 (the shared watchdog: the two human clicks, the routine, the first run), the
   "Wiring the watchdog" section, `gh auth setup-git` and git identity on a second machine,
   the token's documented home in `~/.claude/settings.json` env, the `.mcp.json` trust
   prompt, the plugin version on the machines line, the phone line (O9), the push test (O10).
8. **The watchdog** (`templates/routines/routine-watchdog.md`, rewritten) chases open gate
   rows by owner on the ladder, stamps the heartbeat first on every run, texts through
   smsalert on the late rungs, escalates back to the requester and then the mentor, keeps
   the three older checks, and never flips a state. New `references/alerts.md` is the
   doctrine. Config gains `## Watchdog` with the four timing knobs and the ladder unit.
9. **Retired words.** `escalated` as a state, "triage epic N.M" as a phrase, "a recorded
   message the operator relays" as an approval, `waiting-external` for an internal
   approver, and a chip or form-2 footer for an absent person's gate (now form 3).

Migration note. Existing ventures run `set up bdlc` on the owner's machine once: item 16
adds the properties (GET first, PATCH only what is absent, never rename or remove) and
backfills existing Tasks rows with Kind = action; item 17 wires the watchdog. Until item 16
has run, every gate-creating step degrades to the pre-0.12.0 footer and says so.

## 0.11.3 - 2026-09-28 - the plugin moves to acevans82-labs; collaborators hold read

The plugin repo is now `acevans82-labs/bdlc`, a private repo in a new GitHub organization
owned by Avery, and every collaborator (Kira, Paul, Reid, operator-four) holds read, not
write. Existing clones keep working through GitHub's redirect; doctor check 13 now checks
the remote and repoints it with `git remote set-url` as a plain-state auto-fix. The
bootstrap block, setup, RELEASING, and README all name the new address. No skill
structure changed; the CLAUDE block did not change, so its stamp stays 0.11.0.

Why. 0.11.2 established that a personal private repo refuses `permission=pull`, so every
second machine held write on the plugin, which the owner never wanted: people use the
methodology, they do not edit it, and a machine on an old version should pull, never
diverge. An organization repo grants read, so the plugin moved (owner ruling 2026-09-28,
after the Harbor Lane review). Free-plan private repos cannot carry branch protection,
which is acceptable while the owner is the only writer. The local marketplace path is
unchanged, so nothing about how the app loads the plugin moved.

## 0.11.2 - 2026-09-28 - 0.11.1 withdrawn: GitHub refuses read-only grants on this repo

Collaborators on second machines hold WRITE on `acevans82/bdlc`, exactly as 0.11.0 said.
This release reverts every wording change 0.11.1 made and restores 0.11.0's text; the
CLAUDE block is untouched and its stamp stays 0.11.0.

Why. 0.11.1 shipped an hour earlier on the strength of one observation: the live
collaborator list showed Paul (`operator-two`) holding pull only, which looked like proof that
issue #1's claim ("a personal private repo cannot grant read-only") was wrong. The same
doctor sitting then ran the grant command itself,
`gh api -X PUT repos/acevans82/bdlc/collaborators/kira-morgan -f permission=pull`, and
GitHub answered "Cannot assign kira-morgan permission of read (Validation Failed)". The
refusal is the authoritative test; the pull-only row is an anomaly whose origin is not
known (possibly a grant made under a different repo state), and it is not a mechanism
anyone can use. Lesson recorded for the next person: a single observed row is one
anecdote, the critic's own smell; run the operation before rewriting doctrine on it.
Kira's grant was never changed (the call failed), so no grant needs restoring.

## 0.11.1 - 2026-09-28 - WITHDRAWN by 0.11.2 (claimed read-only grants were possible; they are not)

Kept in the history so the version number is accounted for. Do not act on it.

## 0.11.0 - 2026-09-28 - multi-machine sync: push discipline, Notion sync completeness, the third hosting shape

Every skill step that commits now pushes to origin in the same step, bdlc-doctor gains
check 15 (origin sync: NOT READY on a shared venture with unpushed commits, a pull prompt
when behind, an iCloud-checkout warning) and prints the changelog before offering a plugin
update, discovery mirrors Decisions, Partners, and Tasks rows and not just Venture,
Assumptions, and Metrics, the doctor counts mirror rows by querying each database with
pagination instead of reading the Ventures row's 25-link relation preview, config gains
`workspace_hosting` so the backstop-hosted venture is a named legal shape, setup ends with
the copy-paste bootstrap a fresh laptop needs (also appended to every venture README), the
default clone path moves to `~/Ventures/<slug>` with the iCloud guard and a sync-safe
`.gitignore`, and homework lives under the BDLC page. Every person prompted to pull:
after the pull, say `run the doctor` in each venture and accept the CLAUDE block sync it
offers (the block moved to 0.11.0 and now carries the "Sync discipline" section).

Why. The first shared-venture run (Harbor Lane, acevans82/harbor-lane, 2026-09-01 to
2026-09-28, Avery's machine then Kira's) produced acevans82/bdlc issue #1: seven places
where the method did what the skills said and the result still surprised the humans. Each
patch below cites its item.

1. **Push discipline (issue item 1, highest impact).** Fifty commits of intake, Stage 0,
   Stage 1, canon, governance, and a Board pass sat unpushed on the mentor's laptop for
   four weeks because no skill step, the CLAUDE block, or the doctor ever said "push";
   the second machine cloned an empty template and its doctor concluded discovery had
   never happened. New `references/sync-discipline.md` (pull at session start, push after
   every commit, mirror Notion in the same step, venture artefacts only under the BDLC
   page or the repo, one canon editor at a time, and the commit-and-push block every
   skill runs). Every skill that commits now says so and pushes in the same step:
   discovery at every stage boundary and the kickoff, intake per landed batch, scoping
   at step 12 and the kickoff, critic after every pass, acceptance at accept, closeout at
   step 9, replan at step 5, readout at drafted and at delivered, solo at every state
   flip and closeout, validate on a standalone run, coach at its sync, setup at every
   item that writes. bdlc-doctor check 15 (quick mode included) fetches and requires
   `git log origin/main..HEAD` empty on a tracking `main`; unpushed commits on a shared
   venture are NOT READY with the block as the fix; behind origin prompts a pull. The
   CLAUDE block gains a "Sync discipline" section and its stamp moves to 0.11.0, so
   check 3 offers every venture the sync.
2. **Notion sync completeness (item 2).** Stage 2 step 8 named Venture, Assumptions, and
   Metrics only, while the decision-log template promised a row per entry and the
   Partners database existed for named humans; both were empty until a second machine's
   doctor asked. Stage 2 step 8 now mirrors Decisions (one row per D-nnn) and
   Partners/People (every named human in market.md's referral table and operations.md's
   tools and vendor lines); Stage 3 step 8 mirrors Tasks for every pending action and
   the Decisions added since Stage 2; the mirror is idempotent so the doctor can route
   "re-run the Stage 2 Notion mirror". The decision-log entry format gains a `Category:`
   line matching the Decisions database's Category select, so rows are never blank.
   bdlc-critic's escalation writes the mentor's chosen door as a decision-log entry AND
   its Decisions row, read back, in one step. Acceptance, closeout, replan, readout, and
   solo mirror their decisions the same way.
3. **Doctor check 12 counts from data sources (item 3).** The Ventures row's relation
   properties return the first 25 links with `has_more: true`; the doctor reported "25
   of 34 assumptions linked" and "25 of 40 intake rows linked" when both were complete.
   Check 12 now queries each database filtered on the Venture relation with pagination
   and never reads a relation array as a count; `references/notion-schema.md` carries
   the rule for every skill; the doctor's hard rule 7a says a relation-array number is
   "at least 25", never a count.
4. **The third hosting shape (item 4).** Harbor Lane's mentor hosts the venture in his
   own personal workspace with the operator and investor as page-level guests (chosen
   2026-09-01 to avoid a second workspace's billing): the owner-hosted mechanics with the
   seats reversed. Config could only say `workspace_owner: backstop`, so check 6 flagged
   it forever. Config gains `workspace_hosting: venture-workspace | owner-hosted`,
   independent of `workspace_owner`; check 1 validates both and derives the absent one;
   check 6 reads both and expects the tree in the HOST's workspace; setup's interview
   asks where the venture is hosted and whose workspace; `references/information-
   architecture.md` gains "The three hosting shapes" with the legal combinations and why
   operator + venture-workspace is not a fourth.
5. **Second-machine bootstrap (item 5).** The onboarding phrase lives inside the plugin,
   so a fresh laptop cannot hear it; the clone, marketplace.json, and enabledPlugins
   steps were hand-written. New `templates/repo/README-bdlc-block.md`: a four-step
   copy-paste block (clone the plugin into the marketplace path, one python merge that
   writes marketplace.json, known_marketplaces.json, installed_plugins.json, and
   settings.json without clobbering, relaunch, clone the venture to `~/Ventures/<slug>`
   and say the phrase). Setup item 4 appends it to the venture README; setup's final
   report prints it filled in, with the collaborator grants per person. The doctrine
   states the consequence: a private personal repo cannot grant read-only, so
   collaborators get write on the plugin, guarded by RELEASING.md's one-session rule
   until the plugin moves to an organization repo (verified 2026-09-28: `permission=pull`
   is refused with "Validation Failed" on this repo).
6. **iCloud guard (item 1's second cause, and the ` 2.md` duplicates seen on Avery's
   machine).** The default clone path is now `~/Ventures/<slug>` (was
   `~/Documents/Ventures/<slug>`); setup, onboarding, and check 15 warn when the path is
   under `~/Documents` or `~/Desktop` and `~/Library/Mobile Documents/com~apple~CloudDocs/
   Documents` exists; new `templates/repo/gitignore.md` carries `* 2.*`, `* 2/`, and
   `*conflicted copy*`; no skill runs `git add -A` without printing `git status --short`
   first. The mentor's existing clone under `~/Documents` is grandfathered and warned
   about, never moved by a skill.
7. **Change notice.** `CHANGELOG.md` already existed; it is now read by the doctor. Check
   13, when BEHIND, prints every entry between the installed version and origin (heading
   plus first paragraph) before the pull offer, so Paul, Reid, and Kira see what
   changed. Registry rows gain a `plugin version` column per machine, written by setup
   and refreshed by check 13 after a pull; rows without it are filled by check 8.
8. **Operator-space rule (item 6).** Kira built her homework table in her own Notion
   space and neither the bridge nor the personal connector could read it. bdlc-discovery's
   driver-not-operator section gains the homework handoff (create it under the BDLC page
   or in the repo, name the location), bdlc-coach's epics say the same for every mentee
   artefact, `references/information-architecture.md` gains "The operator's space is not
   the venture's", and check 6 lists venture pages outside the tree when it can see them
   and asks by name when it cannot.
9. **The smaller three (item 7).** Discovery now tells the mentor before the Stage 2 spar
   that an Existing Business (and usually a Fresh Idea) thesis escalates on pass 1 by
   construction, because third-party claims are untestable from a desk, so the mentor
   expects a door choice, not a verdict. The interview transcript records a `driver:`
   line per section so a keyboard handoff is never re-attributed. Recorded calls
   (Granola) are the named default source for driver-not-operator mode.

Not in this release: the plugin does not move to an organization repo (the read-only
grant stays unavailable), and the mentor's grandfathered `~/Documents` clone is not moved
by any skill. This release went in on a branch with a PR at the owner's request;
RELEASING.md notes it as the exception. The parent marketplace's `marketplace.json`
version mirror (RELEASING step 5) is applied on merge, on the mentor's machine.

## 0.10.1 - 2026-08-30 - the stamp measures the block, and doctor now knows it

Doctor check 3 (and bdlc-setup's matching prose, and the block's own header comment) now
compare the venture's BDLC block stamp against the stamp on the installed plugin's
`templates/repo/CLAUDE-bdlc-block.md`, the block's own revision, instead of against the
plugin version in plugin.json.

Why. Found 2026-08-30 on the ASS venture: its CLAUDE.md block was byte-identical to the
current template (stamped 0.9.0, correctly, because 0.10.0 never touched the block and
RELEASING.md step 4 says the stamp marks the block's own revision), yet doctor check 3
flagged a stale-stamp YELLOW because it compared the stamp to the 0.10.0 plugin version.
The repo contradicted itself: RELEASING.md defined one semantics, while doctor, setup,
and the block comment all stated the other. The alternative fix, bumping the template
stamp to the plugin version on every release, was rejected: it would offer every venture
a stamp-only sync diff on every plugin release, churn on a pull-based system built so
nobody is force-updated mid-phase. RELEASING.md step 4 stays the rule; the three places
that misstated the comparison target now agree with it. The block's stamp moves to
0.10.1 in this release because the block itself changed (its header comment stated the
wrong mechanism), so the one sync ventures are offered carries a real diff. Both live
ventures (total-recall, ASS) were synced by hand in the same session.

## 0.10.0 - 2026-08-29 - the handoff chips, the jump, and BDLC's own thread-naming doctrine

Every "work continues in a new thread" handoff is now a spawn_task chip, bdlc-setup
jumps the session into the venture checkout the moment it exists, and the thread-naming
doctrine lands as a local copy at references/thread-naming.md instead of being inherited
from NDLC.

Why. next-step.md form 4 has mandated chips since it was written, and its inheritance
clause said a BDLC copy of thread-naming lands "when the first venture needs it". The
first venture (total-recall, acevans82/total-recall) now exists, and an audit found the
mandate implemented nowhere: spawn_task appeared exactly once in the repo (form 4
itself), no skill emitted a chip, and bdlc-setup had no equivalent of NDLC's THE JUMP.
Worst was bridge mode's ending: .mcp.json loads at session start, so the finishing run
(probe the bridge, adopt the page, create the databases, the Ventures row, ids into
config, doctor) structurally cannot run in the session that wrote the bridge, yet the
skill's only trace of that boundary was a trailing clause in item 8 and a Finishing
section written as if the same session continued. Owner rulings this session
(2026-08-29): convert the FULL role chain, not just the literal "open a new session"
endings, so the imported doctrine and the skills agree from day one; and BDLC epics get
PARALLEL threads with kickoff chips, deliberately diverging from NDLC's single baton
chain, because business epics are human-executed, independently owned, and genuinely
concurrent (scoping starts several at once because owners differ), while the star rides
only the sequential lifecycle chain (setup, intake, discovery, scoping, closeout) and
epic threads are born unstarred.

What changed. NEW references/thread-naming.md: the {venture} · <role> convention and
title table, the star adapted for parallel epics, a role is a birth fact, the four laws
(chips name at birth with the spawn_task tool-description override, humans never
hand-type a title, the successor offers the predecessor's archive and no thread ever
archives itself, a spent thread is replaced by a same-role chip), the baton lives in the
venture checkout (the jump, chips carry cwd, self-heal at claim), chip anatomy, the
condensed sweep and armed-repair-pass machinery, and the form-2 survivors (another
person's machine, cold opens, headless); NDLC's field incidents are cited as the
inherited evidence. next-step.md form 4 rewritten: points at the local doctrine, drops
the NDLC version stamps and the never-true "scoping ends form 4 since 2.46.0" paragraph,
and lists BDLC's actual form-4 endings. bdlc-setup: THE JUMP in item 3; item 8 ends the
session's Notion work and the new "Bridge mode ends twice" section makes the finishing
run a {venture} · setup finish chip, with the precise restart reality (a full app
relaunch when the token was exported after the app launched) and the idempotent form-2
fallback when a restart eats the chip; Finishing hands off with an intake or discovery
chip and the skill picks one, fixing the footer's old "or"; read-back 8 and O4 updated;
the config interview writes local_path. Kickoff chips: bdlc-scoping step 13 and
bdlc-discovery's kickoff spawn one unstarred {venture} · epic {N}.{M} chip per starting
epic whose owner is present; absent owners get the form-2 phrase by name. Build epic
handoffs (scoping, discovery, solo, ndlc-integration.md) go chip-first wearing the NDLC
destination's title and cwd. bdlc-closeout spawns the next phase's scoping chip;
bdlc-intake spawns the discovery chip. Templates: .bdlc/config.md gains local_path (per
machine; another machine's registry row is the authority there) and its thread-title
example loses the NDLC-style star; registry.md gains the local path column item 12
always promised. Three skills that credited references/next-step.md to NDLC now cite
the local file.

## 0.9.0 - 2026-08-29 - the owner-hosted bridge

A third Notion layout: a shared venture living in the OPERATOR-OWNER's personal
workspace, with the mentor and investor as page-level guests on the BDLC page. Config:
`notion_mode: bridge` plus a new companion key `workspace_owner: backstop | operator`
(absent means backstop, today's behavior), chosen at setup by a new "who owns the
venture" question when People has two or more names.

Why. Houses-not-rooms puts a shared venture in a workspace owned by the backstop
because the backstop is the person who stays when an operator changes. For a mentored
solopreneur the operator IS the owner, so that shape inverts: a separate workspace
costs a second workspace's billing and puts ownership with the person who leaves rather
than the person who stays. The mentor's continuity is already covered by the git repo,
which holds all authoritative content; Notion state is a mirror. Houses-not-rooms stays
the default for backstop-owned ventures. The prompting case is total-recall
(acevans82/total-recall): Reid Lambacher operator-owner, Avery mentor plus investor as
guest.

What changed. `references/information-architecture.md` gains "The owner-hosted bridge"
(who-sees-what, the guest rule, one page and one integration per venture, the honest
tradeoff, the standalone-coaching-track precedent it generalizes, the owner-hosted
15-minute test variant, the mode summary row). bdlc-setup: the config interview asks
who owns the venture; item 6 is backstop-only (owner-hosted creates no workspace); item
7 gains the owner-hosted clicks (owner creates the BDLC page, mints `bdlc-bridge-
<slug>` in their own workspace, connects it to the page, guest-shares the page by email
with each other person; never Settings, People); the personal-workspace verifications,
degraded-modes row, hard rule 4, second-ventures fast path, onboarding O4 (guest-share
fix branch), and outputs all learned the layout. bdlc-doctor: check 1 validates
`workspace_owner`; check 6's isolation rule gains the owner-hosted exception (venture
pages allowed in the owner's workspace under the BDLC page tree, guests never promoted
to members). Templates: `.bdlc/config.md` documents `workspace_owner`;
`workspace-setup.md` routes database creation per layout; the CLAUDE block's Notion
bullet covers both bridge layouts (block stamp bumped to 0.9.0). `design-brief.md`
section 6 names the variant. All bridge plumbing (.mcp.json, `integration_env_var`,
one token per venture, password-manager sharing) is unchanged and layout-independent.

## 0.8.1 - 2026-08-29 - stamp/probe agreement

Bug fix. bdlc-setup verified a venture repo's CLAUDE block with `grep "BDLC v"
CLAUDE.md` (item 13's probe and read-back 13), but the block that gets appended
(`templates/repo/CLAUDE-bdlc-block.md`) stamps itself `BDLC block v0.8.0`. The word
"block" in the stamp meant the grep never matched, so setup always reported the CLAUDE
block as missing even when it was present, and a re-run would have appended a duplicate.

The fix changes the two probes to `grep "BDLC block v"` rather than changing the stamp,
because shipped venture repos (total-recall) already carry the `BDLC block v0.8.0` stamp
in their committed CLAUDE.md; changing the probes makes every existing install pass
without touching any venture repo. bdlc-doctor check 3 needed no change: it describes
the check in prose and already says "BDLC block". The template and its stamp are
untouched in this release (the stamp marks the block's own revision, per RELEASING.md).

## 0.8.0 - 2026-08-24 - the consultation, the Board, and sunset overrules

The third feedback sitting, same day as the first two: owner rulings 2026-08-24, cited
per item below. The theme: the persona group became a named Board with a life before,
during, and after every review, and no concern it raises can ever be buried.

**Vocabulary (owner ruling 2026-08-24, third sitting: consultation naming).** The
pre-plan questioning phase is THE CONSULTATION; the formal adversarial sitting is THE
BOARD REVIEW (the persona group is "the Board", its members "board members"; "persona"
survives only as the technical term in internals such as the `critic_panel` knob).
Verdicts are spoken plainly: "the Board approved it / sent it back / escalated". Swept
through `references/critic-ruleset.md`, bdlc-critic, `references/plain-english.md`
(which carries the one line noting the old "panel sitting" name), and the diagram
captions.

**The consultation (same ruling).** New optional-but-default step before drafting a PRD
or epic plan, in bdlc-scoping (Step 8b, "run the consultation on phase N" or epic N.M)
and bdlc-discovery Stage 3 (Phase 0). The convening matrix decides who attends; each
board member, in seat order, asks its questions colloquially; the humans answer
freestyle in unbounded rounds (consult mode: non-binding, not cycle-capped); each
member closes with a WATCHLIST of 2 to 4 items ("official feedback when I see the plan;
here is what I am still concerned about and will push on"). Output:
`docs/phase-N/consultation.md` (new template `templates/canon/consultation.md`) plus
the watchlist copied into the draft's header, where the drafter must address every item
or explicitly flag why not. Board review pass 1 STARTS from the watchlist: each member
checks its own items first, then reads with new eyes.

**Disposition ledger and voice continuity (owner ruling 2026-08-24, third sitting:
voice continuity across passes).** Every board review after the first opens with a
Prior findings disposition table (finding id, member, disposition: resolved | partial |
unaddressed | overruled-standing). Each member dispositions ITS OWN prior findings and
watchlist items IN VOICE before raising anything new, and explicitly acknowledges what
was addressed ("You followed up on my concern about N - this looks solid now, good
work") as well as what was not; fresh eyes for new problems; no re-litigating a
standing overrule. In `references/critic-ruleset.md` and bdlc-critic, including the
pass output format.

**Sunset overrules (owner ruling 2026-08-24, third sitting: overrules must resurface,
never buried forever).** An overrule is a human decision at the mentor or investor
tier, logged in the decision log, and EVERY overrule carries a revisit trigger: the
next phase closeout by default, or an explicit date or metric condition ("when 3 months
of occupancy data exists"). bdlc-closeout gained the OVERRULE DOCKET step (4c, after
the stage decision): each overrule whose revisit has arrived comes back exactly once,
the member re-raises it in voice with any new evidence, and the human re-affirms (new
trigger, logged) or concedes (the finding reopens into the next phase's planning,
handed to bdlc-scoping or bdlc-replan). Standing overrules are listed with their
triggers so nothing is invisible; an empty docket is stated as empty.

**Named board members and @name (owner ruling 2026-08-24, third sitting: named members
with @name summons).** `templates/repo/.bdlc/config.md` gained a `board:` section
mapping the six seats to display names, shipped defaults June (Customer), Marcus
(Competitor), Priya (Regulator), Marge (CFO), Sterling (Skeptical Investor), Dee
(Operator's Advocate); bdlc-setup's interview asks "name your board" (skippable, the
defaults stand). Findings sign with the name, and @<name> in any session summons that
member in consult mode: free-form, non-binding, nothing appended to any plan (an
optional note only if asked); only a minuted board review moves state. Consult mode is
documented in bdlc-critic ("Consult mode") and `references/plain-english.md`.

**Name plus seat on EVERY mention (owner ruling 2026-08-24, third sitting).** A board
member is always written as the name with the seat in parentheses on every single
mention, not just the first per document: "Marge (CFO)" in board review passes,
consultation documents, watchlists, disposition ledgers, escalations, and chat turns
alike. This matches the existing every-mention doctrine in
`references/cite-and-define.md` (owner ruling 2026-07-27, chosen explicitly over
first-mention-per-reply). Stated in `references/critic-ruleset.md`, bdlc-critic, and
the config template; modeled in the worked example.

**Docs and diagrams.** `references/governance.md` gained "The Board" (seats, names,
consultation vs board review, overrule sunsets); `references/design-brief.md` section 8
now describes the full flow (consultation -> watchlist -> draft -> board review passes
with the ledger -> verdict; overrule docket at closeout); diagram 15 was retitled "One
board review" and gained the ledger and watchlist opening; new diagram 16 "A concern's
life" follows one concern from consultation question through watchlist, draft, pass 1
finding, resolution or overrule-with-revisit, the closeout docket, and re-affirm or
concede-reopens. New plain-english entries: the Board, the consultation, a board
review, a watchlist, a disposition, an overrule, a revisit trigger, consult mode,
@name. `templates/repo/CLAUDE-bdlc-block.md` gained the Board paragraph and its stamp
moved to 0.8.0. Every Mermaid block in `references/diagrams.md` (all 17) was extracted
and rendered with mermaid-cli as part of this release; all pass; no semicolons in
sequenceDiagram text, no raw angle brackets in labels beyond `<br/>`.

## 0.7.0 - 2026-08-24 - panel mechanics, the design flow, bidirectional tracks

The second feedback sitting, same day as the first: three owner rulings, 2026-08-24,
each cited below.

**Panel mechanics (owner asked to see the personas showcased: why several get involved,
who gets priority, in what order, how the agents pass work around before it returns to
the planner, and whether rounds are limited).** Codified in
`references/critic-ruleset.md` ("The persona panel") and the bdlc-critic skill:

- The sitting ORDER is fixed, outside-in: 1 The Customer, 2 The Competitor, 3 The
  Regulator, 4 The CFO, 5 The Skeptical Investor, 6 The Operator's Advocate. Market
  reality first (does anyone want this, who eats it), then constraints (is it legal),
  then money (can we afford it), then returns (is it worth it), and ALWAYS LAST the
  Advocate (is the workload humanly doable by the named operator), so every pass ends
  grounded in the operator's actual week.
- ONE PASS = ONE PANEL SITTING, a chain, not a mesh: each persona reads the document
  plus the findings of the personas before it (the CFO prices the Competitor's threat),
  no persona invokes another, a synthesizer dedups and merges, the ruleset checks run
  over the merged set, one verdict comes out. Personas never loop among themselves.
- ROUNDS: the panel sits once per critic pass, and cycle_cap (default 6) already bounds
  the passes, so the worst case is cycle_cap sittings on one document, then a human. No
  separate panel limit exists or is needed.
- The convening matrix is now an explicit table, and the epic-plan row changed with the
  ruling: Outreach and Content add The Customer, Finance/Legal adds The Regulator (the
  Skeptical Investor no longer rides along), Research adds The Competitor (previously
  "whichever lens fits"), Setup adds none, and Build now adds NONE (previously The
  Competitor): a Build plan is an NDLC brief, the software's review is NDLC's critic's
  job, and design taste is HUMAN REVIEW at the design-direction gate, never a critic
  verdict.
- A worked example landed in the ruleset: one abbreviated sitting on an Harbor Lane
  Phase 0 PRD, placeholder numbers only, showing the chain (Customer finding feeds
  Competitor comparison feeds CFO pricing note feeds Investor verdict feeds Advocate
  workload flag).
- `references/diagrams.md` gained diagram 15, "One panel sitting": the sequence from
  submitted document through the six-seat chain, synthesizer, and checks to the single
  verdict, with the cycle_cap note.

**The website design flow (owner ruling: BDLC -> BRD -> Claude Design -> NDLC).** Logged
in `references/ndlc-integration.md` (new section "The design flow: BRD, design system,
then NDLC") and the Build type in `references/epic-types.md`. For website and app Build
epics, BDLC first produces the business brief and a BRD (audience, brand voice,
conversion goals, content inventory, the owned domain, budget, target date), all
critic-sparred as business questions (panel: The Customer, The CFO, The Operator's
Advocate). Then Claude Design produces the visual direction and design system as its own
artifact, and CHOOSING it is HUMAN REVIEW with its own small acceptance line ("we picked
direction B"), because taste is a human judgment and NDLC never kicks off on an unchosen
design. Then the NDLC brief carries BOTH the BRD and the chosen design system, the
design system becomes canon in the product repo, and NDLC builds against them. New
template `templates/canon/brd.md` carries the BRD shape including the design-direction
acceptance line and the handoff line. Diagram 6 gained the design lane as a small second
flowchart under the same heading.

**Bidirectional mentoring (owner asked: Avery mentors Sam on Claude mastery while Sam
mentors Avery on buying and selling cars; ruling: tracks are pairwise AND directional).**
Two people can hold two opposite-direction tracks simultaneously; each track has its own
canon, rhythm, and graduation ladder; roles in one track have zero bearing on the other.
Added to the pairwise section of the bdlc-coach skill and brief section 4e, with the
worked pair, one sentence each; diagram 12 shows the two-way pair.

**Diagram repair, found while verifying.** Diagram 6's closing note carried a semicolon,
and Mermaid sequenceDiagram treats `;` as a statement separator, so the note truncated
and the block failed to parse; the semicolon became a period, and the rule is now: no
semicolons inside any sequenceDiagram message or note text. Every Mermaid block in
`references/diagrams.md` (all 16, including the two new ones) was extracted and rendered
with mermaid-cli as part of this release; all pass, and no raw angle bracket remains in
any label except `<br/>`.

## 0.6.0 - 2026-08-24 - the first feedback batch: DIC, panel critics, pairwise mentoring, the belongs gate

The first owner feedback batch, from the owner and operator reviewing the diagrams
together on 2026-08-24. Seven rulings, each cited below.

**Diagram fixes (`references/diagrams.md`).**

- Diagram 2: both mentor-triage states now display "Mentor triage" (same human, two
  moments; the Mermaid ids stay unique, the labels identical).
- Diagram 6 and a sweep of every diagram: raw angle-bracket placeholders inside Mermaid
  labels break the renderer; `<repo>` became "the product repo", and the sweep verified
  no unescaped `<` remains in any label except `<br/>`.
- Diagram 8: the gantt rendered scrunched and unreadable. Replaced with a plain markdown
  month-grid table (weeks as rows, readouts as columns, x marks) plus a one-line
  flowchart for the cadence. The miss and escalation prose kept.
- Diagram 13: ANA and The Phoenix Foundation removed (see the ANA correction below);
  the shared houses shown are Harbor Lane and Project ASS, with the note that one more
  house appears per shared venture, never sooner.
- Diagram 14 added: the belongs-in-BDLC gate as a decision tree.

**The decision model knob (owner: a full RACI is overkill when the accountable and the
responsible person are the same person).** `.bdlc/config.md` gains
`decision_model: dic | raci`, default dic. DIC = Decide / Inform / Consult: per decision
area, who Decides, who is Consulted before it goes live, who is Informed after.
`references/governance.md` gains "The decision model": how the three tiers map onto DIC
(decide-and-inform = operator Decides + mentor Informed; decide-with-review = mentor
Consulted with a veto; escalate = mentor + investor Decide) and when to pick raci (only
when the doer and the owner are different people - real teams). The template
`templates/canon/raci.md` now offers both shapes (the DIC table as the default, the full
RACI as the raci-mode variant), retitled "Roles and decisions (DIC or RACI)"; the
FILENAME stays raci.md so no citation breaks. bdlc-discovery and bdlc-scoping generate
and patch the doc in the configured shape; the critic's owner check (Check 7) reads
either shape; diagram 5's caption notes the model is configurable.

**Reconcile on claim (owner confirmed Notion is where operators execute; BDLC must
always have current intel and detect drift).** New brief principle 11: every skill, on
claiming a venture, FIRST reads the Notion deltas since the last session (task states,
epic states, dates, operator notes), folds them into its picture, and flags anything
that looks like a replan trigger (a gate metric moved, a time-box blown, an epic killed
by hand) before doing its own work. Notion stays authoritative for state, the repo for
content; no standing listener is needed because sessions and routines are the only
writers of record and the watchdog covers the in-between. One consistent "Reconcile on
claim" paragraph added to bdlc-reporting, bdlc-acceptance, bdlc-scoping, and
bdlc-closeout; noted in `references/information-architecture.md`.

**The critic persona panel (owner wanted more nuanced parts played; ruling: still only
three routines - critic, readout, watchdog - but the critic convenes a PANEL of persona
lenses).** `references/critic-ruleset.md` and the bdlc-critic skill gain the panel:
Skeptical Investor (returns, opportunity cost), The Customer (would the target customer
actually choose this), The Competitor (how incumbents eat this), The Regulator (legal
and compliance exposure), The CFO (cash, burn, fake precision), The Operator's Advocate
(is the workload humanly doable by the named operator). Each document kind convenes a
subset (thesis: all six; phase PRD: Investor, CFO, Operator's Advocate, Customer; epic
plan: Operator's Advocate, CFO, plus type-relevant lenses; canon: Customer, Competitor,
Regulator). Findings are written AS the persona ("The Competitor says:"), the ruleset
checks stay the spine, the verdict stays single. `.bdlc/config.md` gains
`critic_panel: standard | off | custom(<list>)`; diagram 9 gains the panel annotation.

**Multi-tier mentoring (owner asked: Avery mentors Kira AND Kira mentors Atlas?).**
Ruling: tracks are PAIRWISE and this already composes. A person may be mentee in one
track and mentor in another; chains emerge from the pairs with no hierarchy object, and
the tracks stay separate. bdlc-coach and brief section 4e gain the pairwise rule, the
worked chain (Avery mentors Kira on Harbor Lane; Kira mentors Atlas standalone), and
the graduation rung "the mentee now mentors someone" as a legitimate top rung of a
track's ladder. Diagram 12 gains the chain.

**The ANA correction (owner: ANA is a PRODUCT Avery built - an app in NDLC, a proof of
concept, likely never a business; Reid is a person who works on it with Avery; The Phoenix
Foundation example was built on the wrong premise).**
`references/information-architecture.md` and diagram 13 swept: the worked portfolio is
now Avery, Kira, Sam (personal houses) plus Harbor Lane and Project ASS (shared
houses). Mission-kind examples elsewhere stay generic (openharbor.example, an IVF
foundation) without naming partners; the mission kind itself is fully intact.

**The belongs-in-BDLC gate (owner: DeeperCut, ANA, and Inbox-for-Miller are things
built for himself or a friend, not businesses; they should not be in BDLC unless they
show a spark he wants to invest in, and then they onboard WITH the proof point).** New
`references/belongs-in-bdlc.md`: the four-question decision tree (built for yourself or
a friendly with no intent? NDLC only, stop; does someone else depend on it AND will you
invest? no means NDLC only or nothing; profit or outcome picks the kind; an existing
proof point picks the Existing Business route with the proof point riding along), the
worked examples, and the graduation rule. Wired in: bdlc-discovery runs the gate BEFORE
Stage 0 and politely declines what fails it ("this is an NDLC project, not a venture");
`references/ndlc-integration.md` gains "The graduation path: product to venture"; the
README gains a paragraph; diagram 14 draws the tree.

## 0.5.0 - 2026-08-23 - the information architecture: houses not rooms, and the repo bridge

**What shipped.**

- **`references/information-architecture.md`**, the new doctrine for multiple ventures,
  multiple accesses, multiple partners. The three words (account = a person's login;
  workspace = a whole separate Notion, a house; teamspace = a section inside one, a room)
  and the ruling that BDLC uses houses, not rooms. The one rule: one person = one
  personal workspace, nobody else inside, ever; two or more humans on a venture = the
  venture gets its OWN workspace, owned by the backstop, everyone else a member; a solo
  venture may live as a page tree in the owner's personal workspace under the one-link
  rule. The owner's real portfolio as the worked example (Avery, Kira, Sam, ANA;
  Harbor Lane, Project ASS, The Phoenix Foundation) with the who-sees-what matrix.
  Coaching placement: attached tracks in the venture's workspace, standalone tracks in
  the mentee's personal workspace with the mentor as guest. Nothing about a venture in
  anyone's personal workspace; nothing personal visible in a venture workspace.
- **The repo bridge (`notion_mode: bridge`).** Each person's official Notion connector
  points at their personal workspace, permanently; a shared venture is reached through a
  bridge instead. This release ships the repo bridge, Claude Code only: the venture repo
  declares the venture workspace's MCP server in `.mcp.json` (new template
  `templates/repo/mcp.json.md`, Notion's official open-source MCP server, invocation
  verified against Notion's docs at setup time), keyed by an internal integration token
  in each person's local environment. The token never enters the repo; `.mcp.json`
  carries only the env var name (e.g. NOTION_TOKEN_HARBOR_LANE); the token travels by
  password manager or in person, never through chat, the repo, or Notion.
- **The hosted bridge, deferred on purpose (decided 2026-08-23).** For claude.ai chat and
  Cowork: a small MCP server on the owner's Vercel, one token per venture workspace,
  per-person auth so venture access is individually grantable and revocable. It is
  software, so it will be built and hardened as its own NDLC project (`notion-bridge`)
  before BDLC leverages it; BDLC never builds it. Noted in
  `references/ndlc-integration.md`. The claude.ai official connector is assumed
  single-workspace (verify by test, but plan for the bridge).
- **config template:** the Notion section gains `notion_mode: bridge | connector` (bridge
  is the default for shared ventures; connector for solo ventures in the personal
  workspace), `workspace_name`, and `integration_env_var`, beside the existing database
  ids; `teamspace_page_id` became `bdlc_page_id`.
- **bdlc-setup:** new run items 6 to 8 for shared ventures. Notion cannot create
  workspaces via API, so item 6 walks the human through the exact clicks (create
  workspace, name it, invite each person from config with their role noted), item 7
  through the internal integration (settings, integrations, new internal integration,
  copy the token to a password manager) and sharing the BDLC top page with it, and item 8
  writes `.mcp.json` from the template, prints the one export line for the env, and
  verifies with the restart note plus a probe through the bridge. The onboarding path's
  Notion item now handles bridge mode: the new person adds THEIR copy of the token to
  their own env, shared by the owner via password manager or in person. The connector
  path is unchanged. Run items renumbered 1 to 15.
- **bdlc-doctor check 4** is now per-mode: bridge verifies `.mcp.json` exists and names
  the env var, the var is set in this session's environment (unset reports the exact
  export line to add), and a probe through the bridge reaches the venture workspace;
  connector keeps the old probe. Check 6 widened from Recall separation to workspace
  isolation (venture pages never in a personal workspace).
- **Language sweep:** `templates/notion/teamspace-setup.md` renamed to
  `templates/notion/workspace-setup.md` and rewritten (databases created under the BDLC
  top page of the VENTURE workspace, or of the personal workspace for solo ventures);
  every teamspace reference across the plugin replaced with workspace-accurate language
  (README, design brief section 6, notion-schema's isolation rule now pointing at
  information-architecture.md, diagrams, discovery, scoping, coach, the CLAUDE block).
- **plain-english:** entries for a workspace, a house, a bridge, a robot key (integration
  token), and the hosted bridge. **diagrams:** diagram 7 relabeled to the venture
  workspace; new diagram 13, "The houses". **CLAUDE block** gains the bridge line; stamp
  bumped to v0.5.0.

**Why (owner rulings 2026-08-23).** The portfolio stopped being hypothetical: several
ventures, several partners, and none of the partners should see each other's ventures or
anyone's personal workspace. A teamspace is a room, and a room cannot hold that boundary;
a workspace can, so every shared venture gets its own house owned by the backstop. The
official connector is one-house-per-account, so shared houses need bridges: the repo
bridge is shippable today with zero new software, and the hosted bridge is real software
and therefore an NDLC project first (notion-bridge), never a BDLC side effect. And the
plumbing comes before the building: workspaces and access are created and verified (the
15-minute test) before any venture content exists, because content poured into the wrong
house is a migration project.

## 0.4.1 - 2026-08-23 - onboarding a second person and machine

**What shipped.**

- **bdlc-setup, "Onboarding another person (second machine)."** A new path, triggered by
  "onboard <name>'s machine for <venture>", "onboard <name>", "second machine for <venture>",
  "set up Kira's laptop". It runs on the new person's machine with the venture repo URL
  as its only input: reads who they are and their role from the repo's `.bdlc/config.md`
  (buttons); clones or pulls the bdlc plugin into the same local marketplace path as the
  mentor's machine and registers it in marketplace.json (the app may need a restart);
  clones or pulls the venture repo (no access -> the to-do names the mentor as the one
  who adds the collaborator); probes the Notion connector on THEIR account against the
  page and database ids in config (invisible -> the to-do says exactly what to share and
  to whom); wires optional connectors by role (operator: the CRM if configured; investor or
  funder: Notion read only; mentor: whatever the first machine had); runs bdlc-doctor quick
  mode; appends the registry row on that machine and the `machines:` line in config; ends
  with the role's first phrase (operator: "start business discovery" or "run intake";
  investor and mentor: "venture status"). Probe before fix, pull instead of re-clone,
  never copy a token or credential between machines.
- **bdlc-setup, "Machines and accounts" doctrine** near the top, and the frontmatter
  triggers.
- **bdlc-doctor check 8** now also verifies the `machines:` note names this machine's
  person and role (asks with buttons and appends when missing; flags a name not in
  People); quick mode prints one line on first claim, `this machine: <name> (<role>)`.
- **config template:** a `machines:` note under People, informational, one line per person
  (name, role, onboarded date), written by setup and the onboarding path.
- **plain-english:** entries for a second machine, a clone, a collaborator, a connector,
  and a "What should I say?" row for onboarding.
- **README:** Getting started step 4, onboard each other person onto their own machine.

**Why (owner ruling 2026-08-23).** Accounts belong to the backstop, keyboards belong to
the operator. Setup runs ONCE on the mentor's machine because the Notion workspace, the
GitHub repo, and the connectors should be owned by the person who stays when an operator
changes. But discovery and everything after must be driven from the operator's own
keyboard, so the answers are hers and the habit forms at her desk. That means every
additional person is a second clone on their own machine, and bdlc-setup needed an
explicit path for it rather than an implied "do the setup again". State is in the repo and
in Notion, so no machine is precious. The CLAUDE block did not change; its stamp stays.

## 0.4.0 - 2026-08-23 - venture kinds and coaching tracks

**What shipped.**

- **Venture kind.** Every venture carries `kind: business | mission` (`.bdlc/config.md`,
  Notion `Ventures.kind`, asked first by bdlc-discovery before the route). A kind is a
  vocabulary profile, defined in the new `references/kind-profiles.md`: business (default)
  keeps Investor, the investment thesis, revenue / volume / margin, and a ladder ending
  Scalable -> Investable; mission (a philanthropy, non-profit, or cause) has a Funder (a
  donor, a grant, a board, or the founder's own money) in the same seat, an IMPACT THESIS
  (new template `templates/canon/impact-thesis.md`: theory of change, the outcome and for
  whom, cost per outcome, who pays and why they keep paying, sustainability), gate metrics
  of outcomes delivered / cost per outcome / funding coverage, and a ladder ending
  Scalable -> Sustainable with Endowed as an optional sixth rung. Money stays first-class
  for a mission. Brief section 4d; governance.md notes Funder = the investor seat and adds
  the two mission rungs to the stage table; bdlc-readout labels the third readout "funder
  readout" for a mission; bdlc-closeout uses the kind's ladder at the stage decision;
  bdlc-reporting shows the kind on every status line and groups the portfolio with both
  ladder tops; bdlc-doctor checks the knob and the kind's thesis doc; plain-english entries
  for kind, mission, funder, impact thesis, Sustainable; diagram 11 now shows the two
  ladder tops; the checklist says what changes for a mission.
- **Coaching tracks.** A first-class sibling object beside ventures: a mentor-to-mentee
  relationship with its own goals by horizon, decision-rights ladder, rhythm, decision log,
  and epics, living in the same Notion teamspace in a new `Coaching Tracks` database
  (mentee, mentor, observer, mode, `attached_to` -> Ventures, growth thesis, rhythm,
  status). Epics gain `coaching_track` and a `references_epic` self-relation so a coaching
  epic points at a venture epic instead of copying it. Two modes: ATTACHED (wraps a venture;
  the venture stays canonical; coaching epics reference venture epics; the track's goals sit
  beside the venture's; the venture's decision-rights graduation at closeout is the track's
  headline metric; the check-in folds into the operator check-in; the third seat is the
  venture's investor or funder; no thesis of its own) and STANDALONE (no venture; canon =
  goals by horizon plus a short growth thesis, new template `templates/canon/growth-thesis.md`;
  flexible phases; the mentee's own epics; the critic still spars for a real date, a
  contingency, and who measures; readouts = the check-in cadence; no ladder by default;
  optional observer with no gate). Where a track lives: `docs/tracks/<slug>/` inside the
  venture repo when attached, the same path inside a `<mentee>-coaching` repo when
  standalone. New skill `bdlc-coach` (short discovery, epics through the normal typed flow,
  readouts, the graduation report, closeout per phase, attach/detach with history kept).
  bdlc-closeout writes the graduation review to every attached track; bdlc-reporting gains
  a tracks section and a per-mentee view across tracks; bdlc-doctor checks the database and
  relations; teamspace-setup creates them; governance.md, plain-english.md (coaching track,
  attached, standalone, mentee, growth thesis, graduation report), diagram 12, the README,
  and the checklist's "coaching track variant" section cover the rest.
- Brief sections 4d and 4e; `.bdlc/config.md` gains `kind:`, `coaching_tracks_db`, and a
  `## Coaching tracks` section; the CLAUDE block gains one line each for kind and tracks
  and its stamp moves to v0.4.0.

**Why.** Two owner rulings 2026-08-23. First: a philanthropy (openharbor.example, an
IVF foundation) asked whether BDLC needed a different process. Ruling: no. Kinds swap
vocabulary only. The funder is the investor seat, the impact thesis is the investment
thesis with outcomes where revenue sits, Sustainable is Investable with "does funding cover
ops" where "would an outsider fund it" sits, and the critic's money check asks the same
questions (who pays, what if it fails). One process, two word lists, so the portfolio view
and the operator's habits do not fork. Second: coaching Kira on Harbor Lane, or a son
through a football season, is not a venture and must not be forced into one. Ruling:
coaching is a TRACK, a sibling object that attaches to a venture or stands alone, not a
kind. Attached, it is a lens that references the venture and is measured by the
graduation the venture's closeout already computes, so nothing is duplicated and no second
meeting appears. Standalone, the track is the thing, with the smallest canon that still
gives the critic something to attack. Tracks never pollute each other or a venture, and a
person may be the mentee in several at once.

## 0.3.1 - 2026-08-23 - Linear ruled out, on the record

**What shipped.** Design brief section 4c and a line in the NDLC integration table
recording that BDLC uses no Linear integration, not even a pointers-only mirror.

**Why.** Owner asked whether to keep Linear as cheap insurance for a macro roadmap and
notifications. Declined: Notion already holds state, roadmap views, and push; a second
store reintroduces drift for a one-truth operator; and a unified roadmap across ventures
and NDLC products is something a session stitches together on request, not a store.
Written down so the question is not reopened by habit.

## 0.3.0 - 2026-08-23 - named maturity stages, flexible phases

**What shipped.**

- Every venture carries a maturity stage from a fixed ladder: hobby (pre-Hypothesis, the
  thing you graduate from), Hypothesis (a thesis and one proof point), Proof (the core
  transaction repeated by the operator through the intended channel; count and channel are
  the gate metrics), Repeatable (a written playbook a non-founder runs; per-transaction
  economics positive), Scalable (growth constrained by capital, not process), Investable
  (a returns model an outsider would fund; deal terms and governance exist). Brief section
  4b and a "Maturity stages" table in `references/governance.md` (what must be true,
  typical gate metrics, who confirms; the investor tier confirms Scalable and Investable).
- Phases stay flexible per venture. Each phase declares `earns_stage` (a stage or `none`
  for a hardening phase) in the phase plan's new "Stage ladder" block and in the PRD;
  bdlc-discovery Stage 3 and bdlc-scoping require it. Only a closeout moves the stage,
  only on gate metrics: bdlc-closeout gains Step 4b, the stage decision (promote / hold /
  demote) right after the go/no-go, recorded in the decision log at escalate, in the
  closeout doc's new "Stage decision" section, and in Notion `Ventures.stage`. Demotion
  happens when a kill criterion fires or a refuted assumption invalidates an earlier gate.
- The critic's Check 9 now also checks that the earned stage's "what must be true" is
  covered by the phase's gate metrics; new named smell "stage without a gate" (REVISE).
- Notion: Ventures gets `stage` and `Stage earned at`; Phases get `earns_stage` and
  `Stage decision`; teamspace-setup creates them. bdlc-reporting's status line shows
  "stage: X (earned at phase N closeout)" and the portfolio view groups ventures by stage.
  Plain-English entries for "maturity stage" and each rung; diagram 11, the stage ladder.
- Harbor Lane's expected mapping: Phase 0 earns Proof, 1 Repeatable, 2 Scalable, 3
  Investable.

**Why.** Owner question 2026-08-23: should ventures carry release-style names like alpha /
beta / GA, or stay squishy? Ruling: both. The stage vocabulary is fixed so "at Proof" means
one thing across every venture and on the portfolio view; the phases stay squishy because a
Turnaround's first phase and a Fresh Idea's first phase are different work. Decoupling them
keeps phase numbers from pretending to be maturity, and putting the promotion only at
closeout, only on gate metrics, keeps the stage from being earned by effort.

## 0.2.1 - 2026-08-22 - the release ritual, written down

**What shipped.** `RELEASING.md`, ported from NDLC: the same-commit bump + changelog rule,
the CLAUDE-block stamp rule, the marketplace mirror step, pull-based propagation via
doctor check 13 with the 3-day snooze, "building the plugin is not a BDLC venture", one
plugin session at a time, and how a venture's feedback becomes a release.

**Why.** Owner asked whether BDLC carries all of NDLC's update and changelog rules. It had
the mechanisms (README rule, doctor freshness, block stamp) but not the written ritual;
an unwritten ritual drifts.

## 0.2.0 - 2026-08-22 - agents challenge before humans decide

**What shipped.**

- New skill `bdlc-validate`: takes a claim, an assumption id, or a whole document;
  classifies the claim (demand, pricing/comparables, competitors, unit cost, regulatory,
  channel/conversion, timeline, customer behavior); researches it with web search and
  fetch (listings, rate cards, competitor sites, code and statute, industry reports),
  the venture's own connected data (Pipedrive, QuickBooks, Calendar), and base-rate and
  sensitivity reasoning; triangulates two or more independent dated sources per number;
  returns CONFIRMED, NARROWED (with the range), REFUTED, or UNTESTABLE-NEEDS-FIELD-TEST
  with the cheapest real-world test designed and a pass/fail threshold. Writes evidence
  into the assumptions register and a dated `docs/validation/` report, mirrors to Notion
  Assumptions, owns a dated "Competitors and comparables" section in `market.md`, and
  proposes the plan change (reprice, narrow ICP, add a contingency, move a gate metric)
  for the owning decision tier, never applied silently. Worked example on Harbor Lane's
  "$9k/month insurance-paid midterm rent is repeatable", with no invented numbers.
- `bdlc-critic` Check 2 is now two steps: find every unconfirmed assumption the document
  leans on, then dispatch `bdlc-validate` on the batch. CONFIRMED clears; NARROWED is a
  REVISE with the evidence; only REFUTED-needing-a-canon-change and UNTESTABLE escalate
  to the mentor. New named smell "unresearched claim". Thesis and PRD reviews require a
  dated comparables-and-competitors section. Still eleven checks.
- `bdlc-discovery`: Stage 0 validates the proof point and the top three assumptions
  before the sniff-test decision; Stage 2 validates the whole register before the canon
  spar so the critic attacks researched canon; Stage 3 types an epic Research only when
  validate said UNTESTABLE, and the field test is the epic.
- `references/epic-types.md`: Research is the field test or a deliverable that needs
  human relationships; desk research is validate's job inside any skill.
- `references/diagrams.md`: the critic's Check 2 branch now routes through validate;
  new diagram 10, the validation flow. README lists the skill and the fifth principle.

**Why (owner ruling, 2026-08-22).** The critic could only flag an unconfirmed assumption
and escalate to a human, which turned every spar into a homework list for the mentor.
BDLC must do its own work first: know when a claim needs challenging, go research
comparables, competitors, pricing, demand signals, regulations, and cost benchmarks, and
come back with evidence that confirms, refutes, or narrows the claim, strengthening the
plan. Humans decide; agents do the legwork. Behavior claims are the line: research can
narrow what a contractor will do, only a field test can settle it, and the skill never
fakes a finding.

## 0.1.1 - 2026-08-22 - diagrams

**What shipped.** `references/diagrams.md`: nine Mermaid diagrams covering the venture
lifecycle, discovery's four stages and two spars, one epic's states through acceptance,
the three humans and their gates as a sequence, decision rights, the NDLC handoff, where
content/state/observed sources live, the operating rhythm, and the critic's checks.

**Why.** Owner request: the methodology has to be diagnosable by eye before the first
venture runs through it, so feedback lands on the shape, not the prose.

## 0.1.0 - 2026-08-22 - the scaffold

**What shipped.** The whole plugin skeleton, derived from NDLC v2.46.0: twelve skills
(setup, doctor, intake, discovery, scoping, critic, acceptance, readout, closeout,
reporting, replan, solo), the references (design brief, NDLC integration contract,
business-plan checklist, governance, epic types, critic ruleset, Notion schema, plain
English, cite-and-define), and the templates (venture config, CLAUDE block, every canon
and governance doc, three optional routines, the Notion teamspace setup).

**The decisions behind it** (owner rulings, 2026-08-22, first venture "Harbor Lane"):

- **Sibling, not fork.** BDLC keeps NDLC's planning ontology and critic loop and drops
  the git/PR/label/test machinery entirely. Software inside a venture is an NDLC job in
  its own repo; BDLC's Build epic is a brief and a wait, never a build.
- **Notion is the state store and the human surface**, in its own teamspace, isolated
  from the owner's other Notion systems (Recall stays unpolluted; one link in, nothing
  out). The venture repo holds authoritative content; Notion holds authoritative state.
- **Three roles, three gates:** operator accepts epics, mentor reviews verdicts and
  with-review decisions, investor gates phases and capital. Decision Rights, Operating
  Rhythm, and RACI are canon, produced by discovery, graduated at closeout.
- **Agents score, humans report.** Every metric carries a source. An agent never fills
  an outcome it cannot observe; the operator reports to mentor and investor on the
  Operating Rhythm cadence, and the readout skill drafts, never sends.
- **Money and time are canon.** Budget, burn, runway, investor deal terms, target
  dates, critical path, time-boxes, done-enough rules, kill criteria - all attacked by
  the critic.
- **Teaching is structural:** every epic carries "what the operator learns here";
  critic verdicts are written for a learner; "driver ≠ operator" lets the mentor drive
  while the operator answers.
- **Deeper discovery than NDLC's primer**, driven by a checklist that cannot be skipped,
  and an intake skill that combs prior material first so discovery confirms instead of
  re-asking.

**Not yet done.** No venture has run through it. Expect the first discovery (Almost
Home) to patch the checklist, the Notion schema, and the critic ruleset; those patches
are 0.2.0.
