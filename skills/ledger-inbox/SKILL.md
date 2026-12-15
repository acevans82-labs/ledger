---
name: ledger-inbox
description: The per-person inbox for a Ledger venture. A gate is a Notion Tasks row (Kind gate) owned by the person who owes an answer and requested by the person whose step is waiting; this skill lists the gates owed to the person at this keyboard, takes their answer from their own machine, snoozes or reassigns a gate, and offers the create-gate helper that every other skill calls when the person it needs is not in the session. The inbox records the answer twice (the decision log and the Decisions row) and closes the task; the owning skill applies it on its next claim. Also computes who is blocking whom across people, tasks, and epics for ledger-reporting. Use when the user says "what's waiting on me", "my inbox", "what do I owe", "which gates do I owe", "approve epic N.M", "reject epic N.M", "resolve the escalation on <doc or epic N.M>", "cast my gate vote for phase N", "decide the stage for phase N", "rule on the overrule D-nnn", "review canon patch <n> for phase N", "rule on graduation for <category>", "confirm my answers", "confirm the deal terms", "decide <task name>", "answer task <name>", "snooze task <name> for <duration>", "assign <name> to <task>", or "add my phone number". "What is blocking <name>" is shown by ledger-reporting (Section J), which calls this skill's computation.
---

# Ledger-Inbox Skill

> **Layout first (2.0).** Read `references/layout.md` before anything else. On a 1.x venture (`.bdlc/config.md`, no `.ledger/`) read every `.ledger/` path in this skill as `.bdlc/` and `~/.claude/ledger/` as `~/.claude/bdlc/` when the former is absent, and run exactly the 0.12.0 behavior: no 2.0 database, no DCI regeneration, no forecast ladder, no vaults.

## Purpose

Gates are Notion objects. When a skill reaches a step that needs a yes, a vote, a ruling, or a confirmation from a person who is not in the session, it does not park the epic in `waiting-external` (third parties only) and it does not ask the operator to relay a text. It creates a gate: a Tasks row with `Kind` = gate, owned by the person who owes the answer, requested by the person whose step is waiting, chased by the watchdog on its ladder. The inbox is where a person sees what is owed to them and answers it from their own machine, with a phrase. Nobody texts anybody by hand; the ladder does the chasing.

The rule that keeps this simple: **the inbox records, the owning skill applies.** Answering a gate writes the decision down (the decision log and the Decisions row), closes the task, and tells the requester. It never accepts the epic, edits canon, moves a stage, or patches decision-rights. The skill that opened the gate does that on its next claim, reading the recorded answer.

This is written for any number of people. Five people on five machines see five different "waiting on you" lists and one shared picture of who blocks whom.

## Trigger phrases

In the frontmatter. The gate phrases (`approve epic N.M`, `cast my gate vote for phase N`, and the rest of the per-gate table) are the exact `Phrase` values the create-gate helper writes onto the row, so the phrase a person reads in a Notion push is the phrase they say here. "what's waiting on me", "my inbox", and "what do I owe" list; "what is blocking" computes chains; "add my phone number" is the one config edit. Runs in place, in whatever thread the person is in; it has no thread title of its own (`references/thread-naming.md`, helpers are jobs, not roles).

## Inputs

- `.ledger/config.md`, three things from it:
  - the `## People` lines, in the shape `- <name>: <roles>, notify: notion, smsalert:<digits>, email: <address>` (roles comma-separated; `email:` is the address of the person's Notion account, used for owner resolution; `smsalert:` is the watchdog's text rung).
  - the `machines:` lines, in the shape `- <name>, <role>, onboarded <date>, plugin <version>`. The person at this keyboard is the `machines:` line ledger-doctor prints as `this machine: <name> (<role>)`; "this person" below always means that line.
  - `## Notion`: `notion_mode`, `notion_server`, the database ids (`tasks_db`, `epics_db`, `phases_db`, `decisions_db`), `venture_page_id`.
- Notion Tasks, property names exactly as `references/notion-schema.md` spells them:
  - identity and links: Name, Venture, Epic, Phase, Decision, Points to (a repo path when there is no epic or phase)
  - people: Owner (person: who owes the answer), Requested by (person: whose step is waiting)
  - state: Status (select: todo, doing, waiting, done, dropped), Kind (select: action, gate), Gate type (select: approve-epic, escalation-door, gate-vote, stage-decision, overrule-ruling, canon-patch, graduation, confirm-answers, confirm-terms, tier-decision, other)
  - the ask: Phrase, Notes, Source
  - the clock: Due, Gate since, Answered, Snoozed until, Chase count
  - dependencies: Blocked by (self relation; back-relation Blocks)
- Notion Epics: Needs human (checkbox, derived: true while an open gate points at the epic), Escalation reason, Blocked by (self relation), State. Notion Phases and Decisions per the schema.
- `docs/governance/decision-log.md` (the next D-nnn and the entry format), `docs/governance/decision-rights.md` (categories and tiers).
- `docs/discovery/interview-transcript.md` and `docs/canon/assumptions.md`, for confirm-answers only.
- **Tool mapping, stated once.** Connector mode (solo ventures) uses the official Notion connector tools; bridge mode uses the server named `notion-venture` from the repo's `.mcp.json`, which exposes the raw API endpoints. Never a personal-workspace connector for a bridge venture. Every count comes from a paginated query (follow `has_more` and `next_cursor` to the last page), never from a relation array.

  | Operation | Connector mode | Bridge mode (`notion-venture`) |
  |---|---|---|
  | find a page or database | notion-search | API-post-search |
  | query Tasks, Epics, Phases, Decisions | notion-query-data-source | API-post-database-query |
  | create a row | notion-create-pages | API-post-page |
  | update a row | notion-update-page | API-patch-page |
  | resolve a person | notion-get-users | API-get-users |
  | the mention comment | notion-create-comment | API-create-a-comment |

## Reconcile on claim

On claiming the venture, before any step below:

1. **Pull first.** `git pull --ff-only origin main` (`references/sync-discipline.md`, rule 1: a pull that cannot fast-forward stops the session at that line).
2. **Read the Notion deltas** since the last session of record: task states, epic states, dates, and notes that changed while no session was watching. Fold them into the working picture.
3. **An answered gate resumes the step that opened it.** A row with Status done and Answered set means: say which skill and which step, with the recorded answer, before doing anything else; that skill continues from its "who resumes" cell in the per-gate table.
4. **Flag replan triggers** (a gate metric that moved, a time-box that blew while nobody was looking, an epic killed by hand) before this skill's own work. ledger-replan decides; this skill only names them.

## Process

### Step 1: The create-gate helper

Other skills call this by name, "ledger-inbox's create-gate helper", with a gate type, an owner, a target (an epic, a phase, a decision, or a repo path), and a phrase. It runs in place, in the caller's session, and returns either the new row or an already-recorded answer.

1. **Repo-only guard.** If the venture has no Notion (repo-only mode), no gate can exist. Skip the helper, warn loudly in the turn ("no Notion: this gate cannot be created or chased"), and fall back to a footer that names the person and the phrase they must say on their own machine. The caller does not pretend the answer will arrive by itself. This is the one place an absent person's answer is a form-2 footer (`references/next-step.md` makes every other one form 3), because there is no gate to point at:

   > **Next:** ask Avery to open a Ledger session on his machine and paste:
   >
   > ```
   > approve epic 0.2
   > ```
2. **Resolve the owner.** Call get-users (notion-get-users or API-get-users, per the tool mapping). On a 1.x venture (`.bdlc/config.md`) match exactly as in 0.12.0: the `email:` token first, else the display name case-insensitively; any doubt is unresolved. On a 2.0 venture use the ladder in `references/contracts.md`, "People matching" (2.0.1): the `email:` token against the user's email first; else the display name case-insensitively, which is certain only when that name is unique among the venture's `## People` lines. A name shared by two People lines, a first name only, or several users answering to it is a candidate, and a gate row is chased by text, so a candidate never becomes the Owner: Owner stays blank, Notes opens with `owner: <name> (candidate match, review; best <name>, runner-up <name>)`, and the turn says so in one line. Unresolved means Owner stays blank, Notes opens with `owner: <name> (unresolved in Notion)`, and the turn says so in one line with the fix (add `email:` to that People line). Never guess a person.
3. **Idempotency by title.** The row's Name is `GATE: <gate type> · <target> · <owner>`. Before creating, query Tasks (paginated) filtered Venture = this venture, Name equals that title, Status todo or doing. A hit is reused: return it, do not create a second. Then query the same title with Status done; a done hit with Answered set means the answer already exists: return the answer to the caller instead of creating anything, so a re-run of the calling step continues rather than re-asking.
4. **Create the row**, one property at a time, nothing left to a default:
   - Kind = gate; Gate type = the caller's type
   - Owner = the person resolved in step 2
   - Requested by = this person (the `machines:` line of the session creating the gate)
   - Status = todo
   - Phrase = the exact phrase the owner will say, from the per-gate table
   - Source = the calling skill
   - Gate since = now
   - Due = the epic's time-box end or the phase's target date when one exists, else blank
   - Epic, Phase, Decision, Points to = whichever the target implies (Points to carries a repo path only when there is no epic or phase)
   - Blocked by = the blockers the caller names, when it names any
   - Notes = what is owed, in two plain lines: what the person must decide, and what happens with each answer
   - page body = the numbered options, the tier and its gist, the draft's repo path. Never the document itself: the repo holds content, the row holds the pointer.
5. **Rung 0: the Notion mobile push.** Post a comment on the task page and on the epic or phase page: `@<owner> GATE: <what is owed>. Say "<phrase>" in a Ledger session on your machine.` The @-mention is what reaches the owner's phone; a row with no mention is a row nobody knows about.
6. **Set the derived flag.** Set `Needs human` = true on the epic the gate points at. When the gate type is escalation-door, also write `Escalation reason` on the epic (the critic's one-line reason). A phase-targeted gate sets nothing on an epic.
7. **Read back, then hand off.** Read the row back and confirm Kind, Owner, Phrase, and Gate since landed. Return the row to the caller. The caller runs its own commit-and-push block (`references/sync-discipline.md`) for whatever draft it saved; the helper commits nothing.
8. **Multi-owner gates.** When several people owe the same answer (an escalate-tier approval needs the mentor and the investor; a phase gate needs every voter), create one row per owner with the same target and the same phrase. The caller resumes only when every row is done; a single answer is a partial, and the caller says which rows are still open.

The caller's turn, when the helper returns a new row, says one line in this shape before its footer:

> Gate created: approve-epic (the mentor's yes at decide-with-review, the tier where the operator proposes and the mentor approves) on epic 0.2 (Contractor outreach, the first five contractor calls), owed by Avery (mentor), requested by Kira. Avery's phone gets the Notion push now; the watchdog chases from rung 1.

### Step 2: The answer flow

The frame below is common to every gate type; the table after it names what differs.

**The common frame:**

- (a) `git pull --ff-only origin main` first. The log this step appends to must be current.
- (b) **Owner equality.** This person (the `machines:` line) must equal the task's Owner. Otherwise refuse, in these words: "this gate is owed by <owner>; your saying yes does not close it." A mentor may answer a gate whose Owner is the mentor, never one owed to someone else. The one exception is `assign` (Step 3), which moves ownership first; after a reassign the new owner answers. The refusal is not a dead end: it ends by listing what this person does owe.

   > This gate is owed by Avery; your saying yes does not close it. Avery's phone has the push; the watchdog chases him. You owe nothing right now.
   >
   > **Next: nothing**; Avery's answer lands as an ANSWERED comment on the epic page, and your next claim of epic 0.2 finishes the acceptance.
- (c) **Buttons when the answer is a pick.** Present the options with AskUserQuestion (the table's Buttons column), with the tier and its gist and the target cited and defined above them. Free-text answers (a reason, a condition, a correction) are asked for after the pick when the table says they are required.
- (d) **Write the decision twice.** Append the next D-nnn to `docs/governance/decision-log.md` in the template's format, then create the Decisions row with the same fields and the Epic or Phase relation, and read the row back. The entry, with the gate's values in place:

   ```
   ## D-{{nnn}} {{gate type}}: {{target}}
   - Date: {{today}}
   - Tier: {{from the gate's page body}}
   - Category: {{per the per-gate table}}
   - Status: decided
   - Proposed by: {{the Requested by person}}
   - Decided by: {{the Owner}} on {{today}}
   - Epic: {{N.M title | none}} (Phase: {{Phase N name}} when the target is a phase)
   - Cost: {{from the page body | none}} | Reversible: {{yes cheaply | yes at cost | no}}
   - What: {{the button picked, plus the reason, condition, or correction text}}
   - Why: {{the owner's words, verbatim}}
   - Leans on: {{A-nn | none}}
   - Review note: {{approve | revise: ... | escalate: ...}}
   - What the operator learns: {{one line, written for the learner}}
   ```

- (e) **Close the task.** Status = done; Answered = today; Notes appended with the answer verbatim and `answered by: <name> on <machine>`; Decision relation set to the new row. Then query Tasks (paginated) for any other Kind gate, Status todo or doing, pointing at the same epic; when there is none, clear `Needs human` on the epic.
- (f) **Tell the requester.** Comment on the epic or phase page: `ANSWERED: <phrase> -> <answer>`, mentioning the Requested by person.
- (g) **Commit and push** the log with the commit-and-push block from `references/sync-discipline.md` (`git status --short`, read it; stage by name; commit; `git push origin main`; `git status -sb` clean). The Notion writes and the push are one step.
- (h) **Footer.** Form 3 when the owning skill's step finishes on someone else's machine; form 2 (the phrase in a fence) when the next step is this person's own. The two shapes:

   > **Next: nothing**; Kira's next claim of epic 0.2 finishes the acceptance.

   > **Next:** in this thread, say:
   >
   > ```
   > close out phase 0
   > ```

**The per-gate table:**

| Gate type | Phrase(s) | Buttons | Writes beyond the frame | Category | Who resumes, from where |
|---|---|---|---|---|---|
| approve-epic | `approve epic N.M`, `reject epic N.M` | Approve / Reject (reason required) | nothing else; the epic stays in-progress | the epic's own category from its prompt, else epic-acceptance | ledger-acceptance "Finishing" step 1 on the operator's next claim; a rejection lands at its "When it is structurally wrong" |
| escalation-door | `resolve the escalation on <doc or epic N.M>` | the pass's numbered options [1] [2] [3] | epic in-review to planned for [1] and [2]; untouched for [3] with the footer `park epic N.M` (replan owns park and kill); Escalation reason cleared; this is the critic's "written twice" step | escalation | the calling skill (discovery Stage 2 step 7 or Stage 3 step 5, scoping Step 11, solo Step 4.3) at its next claim; a standalone spar's footer names the author's revision |
| gate-vote | `cast my gate vote for phase N` | GO / GO WITH CONDITIONS (conditions required) / NO-GO / STOP THE VENTURE | one entry per vote: "Phase N gate vote: <name>: GO" | phase-gate | ledger-closeout Step 4 when every voter's row is done; it writes the consolidated "Phase N gate" entry citing them |
| stage-decision | `decide the stage for phase N` | PROMOTE / HOLD / DEMOTE | the entry only; Ventures.stage is never written here | stage | ledger-closeout Step 4b |
| overrule-ruling | `rule on the overrule D-nnn` | RE-AFFIRM (new revisit trigger required) / CONCEDE | entry cites the old D-nnn | overrule | ledger-closeout Step 4c |
| canon-patch | `review canon patch <n> for phase N` (or `for solo <slug>`) | Accept / Modify (text) / Reject | the entry only; canon is never edited here | canon changes | ledger-closeout Step 5 or ledger-solo Step 6.2 apply accepted patches |
| graduation | `rule on graduation for <category>` | Graduate / Keep with review / Tighten to escalate | entry with Graduation event true | graduation | ledger-closeout Step 6 patches decision-rights.md |
| confirm-answers | `confirm my answers` | per question: Confirmed / Wrong, correct it / Not sure | the ONE gate that writes the transcript and the register instead of the log: `docs/discovery/interview-transcript.md` lines gain "(answered: <name>, confirming <driver>'s pre-answer, via inbox <date>)"; register rows flip; no D-nnn | none | ledger-discovery at the stage's hard stop |
| confirm-terms | `confirm the deal terms` | Confirmed / Not as I understand them (text) | entry | deal-terms | ledger-discovery Stage 1 or 2 (thesis) or ledger-closeout Step 5 |
| tier-decision | `decide <task name>` | Apply / Reject, keep the plan / Park for the next readout (validate), or Approve / Reject (replan) | entry | the recommendation's own category | ledger-validate step 6 or ledger-replan Step 1.6 |
| other | `answer task <name>` | free text | Notes only; a D-nnn only when the task page says "log: yes" with a Category | as stated | the creating skill |

**The inbox records; the owning skill applies.** It never accepts an epic, edits canon, moves a stage, patches decision-rights, or renumbers. Every "who resumes" cell is a step in another skill that reads the answer on its next claim; this skill's job ends at the pushed log and the closed row.

Reading the table:

- **Phrase(s)** is the exact `Phrase` the helper writes on the row; the person says it verbatim, on their own machine, and the Notion push quotes it.
- **Buttons** are the AskUserQuestion options in the order shown; "required" in a parenthesis means a free-text follow-up is asked before anything is written.
- **Writes beyond the frame** is everything the answer touches besides the log entry, the Decisions row, the task closure, and the comment. "The entry only" means the frame is the whole write.
- **Category** is the `Category:` line of the entry and the Decisions row's select; it must match an option the migration seeded (`references/notion-schema.md`, Decisions).
- **Who resumes** is the owning skill's step that reads the recorded answer at its next claim. In the confirm-answers row, "<driver>" is the person who drove the interview in driver mode while the operator was absent (ledger-discovery's driver-vs-operator mode).

**A worked answer (the shape every answer turn takes):**

> Avery, on his own machine: "approve epic 0.2"
>
> Skill: "Gate found: approve-epic on epic 0.2 (Contractor outreach, the first five contractor calls), owed by you, requested by Kira three days ago. Tier decide-with-review (Kira proposes, you approve before it goes live). Kira's draft acceptance is at docs/phase-0/epic-2/acceptance.md: four of five criteria met, one partly (AC-4, "three contractors agree to a second call": two agreed). Approve or reject?" [Approve] [Reject]
>
> Avery: Approve. "Two second calls is enough signal to move; the third was a cold list."
>
> Skill: "Answered: approve epic 0.2 -> Approve. Logged as D-018 (approve-epic: epic 0.2) in the decision log and the Decisions row, read back. The gate task is done; Kira has the ANSWERED comment on the epic page. Epic 0.2 stays in-progress until her acceptance step finishes it. Pushed.
>
> **Next: nothing**; Kira's next claim of epic 0.2 finishes the acceptance."

The answer turn always says four things: what was answered and how, where it was written (D-nnn cited with its title), what did not change (the epic's state), and who finishes it.

### Step 3: Listing, snooze, assign, and the phone line

**Listing** ("what's waiting on me", "my inbox", "what do I owe"). Paginated Tasks query: Venture = this venture, Kind = gate, Status todo or doing, Owner = this person, Snoozed until blank or past. One line per gate: the gate type with its gist, the target cited and defined (the epic with its name and one-clause identity, the phase with its name, the decision with its title), owed since (Gate since), days open, requested by. When exactly one gate is listed, its Phrase goes in a fence as the footer (form 2); when several, present them as buttons (AskUserQuestion) and the pick's Phrase runs the answer flow. Zero gates is a form-3 footer naming what will ping them (the Notion push when a gate is created). The shape, filled with real values:

> Waiting on you, Avery (mentor): 2 gates.
>
> 1. approve-epic (your yes at decide-with-review) on epic 0.2 (Contractor outreach, the first five contractor calls), owed since 2026-09-26 (3 days), requested by Kira.
> 2. canon-patch (accept, modify, or reject one proposed canon change) patch 2 for Phase 0 (First placement), owed since 2026-09-28 (1 day), requested by Kira.
>
> [approve epic 0.2] [review canon patch 2 for phase 0]

**Snooze** ("snooze task <name> for <duration>"). Owner only. Ask for the reason; it is required. Set `Snoozed until` = now plus the duration, reset `Chase count` to 0, append `SNOOZE <duration>: <reason>` to Notes. The watchdog filters the row out until the date passes, then the ladder restarts from rung 0. No decision-log entry: a snooze is not a decision. The turn says the date the chase resumes:

> Snoozed: approve-epic on epic 0.2 (Contractor outreach, the first five contractor calls) until 2026-09-30 09:00 (on a showing). The chase restarts from rung 0 then; Kira can see the date on the row.

**Assign** ("assign <name> to <task>"). Allowed only by the current Owner, the Requested by person, or the mentor; anyone else is refused with the owner named. Resolve the new owner as the helper does (step 2). Change Owner; retitle the row's owner segment so the helper's idempotency key still matches; post a mention comment to the new owner on the task page in the rung-0 shape; append `reassigned from <X> by <Y>` to Notes. Gate since is not reset: the age of the question is the age of the question. No decision-log entry.

> Reassigned: approve-epic on epic 0.2 (Contractor outreach, the first five contractor calls) from Avery to Paul (investor), by Kira (the requester). Paul's phone gets the push now; the gate is still 3 days old and the watchdog counts from there.

**The phone line** ("add my phone number"). Ask for the number as digits with the country code first and no plus sign. Edit this person's own People line in `.ledger/config.md` to add `smsalert:<digits>` (or replace the existing token), then commit and push with the commit-and-push block. This is the only config edit this skill makes; it never touches another person's line. Say in one line what the number buys: the watchdog's text rung, once a gate is older than `sms_after_hours`.

> Added `smsalert:<digits>` to Kira's People line, committed and pushed. The watchdog texts this number once a gate of yours is older than 8 hours (`sms_after_hours`), and on every daily chase after; the Notion push still comes first.

### Step 4: Who is blocking whom

Read-only. ledger-reporting Section J cites this computation; when reporting answers "what is blocking <name|me|epic N.M>" it narrows the output to that person or epic.

1. **Open gates.** Every Kind gate, Status todo (or doing) row means "the Owner blocks the Requested by person on <gate type>". Paginated query, never the relation array.
2. **Task chains.** Follow `Blocked by` on Tasks transitively: a task blocked by a gate is blocked by that gate's owner, and a task blocked by that task inherits the same blocker.
3. **Epic chains.** Follow `Blocked by` on Epics among non-terminal epics (not accepted, parked, or killed), transitively, and join them to the gates and tasks that point at each epic.
4. **Output, per person.** Two lists: **owes** (the gates where this person is Owner) and **waiting on** (the gates and chains where this person is Requested by, or owns a blocked epic). One line per chain, cited and defined, oldest first. The shape:

   > **Kira (operator).** Owes: nothing.
   > Waiting on: Avery (approve-epic, 3 days) -> epic 0.2 (Contractor outreach) acceptance -> epic 0.4 (Listing copy, blocked by 0.2).
   >
   > **Avery (mentor).** Owes: approve epic 0.2 (3 days); canon patch 2 for Phase 0 (1 day).
   > Waiting on: Sam (gate-vote, 6 days) -> Phase 0 closeout -> Kira's Phase 1 scoping.
   >
   > **Sam (investor).** Owes: cast my gate vote for phase 0 (6 days). Waiting on: nothing.

   A cycle (A blocked by B blocked by A, at any depth) is a finding, printed first and named as one, with the rows in it: "CYCLE: epic 0.3 (Adjuster outreach) blocked by epic 0.4 (Listing copy) blocked by epic 0.3; nothing in it can start until ledger-replan breaks it." A snoozed row shows its `Snoozed until` date in place of days open. The computation works for any number of people; every person appears once, even with nothing owed and nothing waited on.
5. **Narrowing.** "what is blocking me" prints only this person's two lists; "what is blocking <name>" prints that person's; "what is blocking epic N.M" prints the chains that end at that epic and the gate or epic at the head of each. The full picture is ledger-reporting's, in Section J.

## Hard rules

1. **Owner equality.** Only the task's Owner answers it, from their own machine. A mentor answers the mentor's gates; nobody answers for someone else. `assign` moves ownership first, in the open.
2. **The inbox records; the owning skill applies.** This skill never accepts an epic, edits canon, moves a stage, patches decision-rights, or renumbers. It writes the answer and closes the row.
3. **Every answer is written twice and pushed.** The decision-log entry and the Decisions row carry the same fields, read back, then the commit-and-push block (`references/sync-discipline.md`). An answer on one laptop is not an answer.
4. **A comment on a task is a note, not an answer.** The only thing that closes a gate is its Phrase said in a Ledger session by its Owner. A "yes" typed into Notion changes nothing and the watchdog keeps chasing.
5. **Gates are never created in repo-only mode.** The helper skips, warns loudly, and the caller's footer names the person and the phrase.
6. **Multi-owner gates are one row per person.** Never one row with two owners; the caller resumes only when every row is done.
7. **Never text anyone from a session.** The watchdog owns the ladder (bump, text, back to the requester); a session's reach is the @-mention comment, nothing more.
8. **Every Notion write is read back.** An unverified Status = done is a gate that silently stays open on every other machine.
9. **Every count comes from a paginated query**, never a relation array (`references/notion-schema.md`, "Counting rows").
10. **No em-dashes.**
11. **Plain English and cite and define on every human-facing turn** (`references/plain-english.md`, `references/cite-and-define.md`): every epic with its name and one-clause identity, every tier and gate type with its gist, every D-nnn with its title, on every mention.
12. **The next-step footer on every human-facing turn** (`references/next-step.md`); button turns exempt. A gate owed by an absent person is form 3, never form 2.

## Outputs

- A Tasks row per gate per owner (Kind gate, Gate type, Owner, Requested by, Phrase, Gate since, relations, Notes), with the rung-0 mention comments on the task page and the epic or phase page
- `Needs human` set on the epic at creation, cleared when the last open gate pointing at it closes; `Escalation reason` for escalation-door gates
- On an answer: the D-nnn entry in `docs/governance/decision-log.md` and the matching Decisions row; the task closed (Status done, Answered, Notes, Decision relation); the `ANSWERED:` comment; the commit and push
- For confirm-answers only: `docs/discovery/interview-transcript.md` lines and assumptions register rows, no D-nnn
- The per-person listing ("waiting on you") and the who-blocks-whom chains for ledger-reporting Section J
- `Snoozed until`, `Chase count`, Owner, and Notes changes for snooze and assign
- The `smsalert:` token on this person's own People line, committed and pushed

## What this skill does NOT do

- Does not accept epics (ledger-acceptance applies an approve-epic answer on the operator's next claim).
- Does not spar or run the critic (ledger-critic opens escalation-door gates; the mentor's answer routes back to the calling skill).
- Does not close phases, count votes, or move the stage (ledger-closeout reads the gate-vote and stage-decision rows).
- Does not edit canon or patch decision-rights (ledger-closeout and ledger-solo apply accepted canon patches and graduations).
- Does not run the watchdog or its ladder; it never bumps, texts, or escalates on its own (`templates/routines/routine-watchdog.md`).
- Does not create action tasks for pending work; the owning skills create Kind = action rows, and this skill lists only Kind = gate.
- Does not edit any config line other than this person's own `smsalert:` token.
