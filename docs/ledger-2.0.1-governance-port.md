# Ledger 2.0.1: porting Recall's agent governance

## Implemented in 2.0.1 (items 1 to 9; item 10 stays a proposal)

Open questions 1 to 3 were applied with defaults and are flagged for Avery: comments for
nudges and chases only; a name-only match is certain only when unique in `## People`,
otherwise candidate; drop or pause on the node's DCI decider's words (solo: the operator).

- `references/helpers.md`: no row, no writes; "What no helper ever does"; "Live or
  unattended" (edit scope, Questions parking); runner-up in Evidence; best-candidate link;
  log hygiene; no duplicates beyond the source id; never overwrite with older information;
  "Status and comments"; integration revocation as the off switch.
- `references/contracts.md`: "People matching" ladder; `people`, `account`, `contact` rows.
- `references/structure.md`: link the lowest node; status changes pointer.
- `references/notion-schema.md`: Helper log Evidence note names the runner-up.
- `skills/ledger-helpers/SKILL.md`: shared step 0, steps 2, 3, 6; Questions in My Ledger
  check; Meeting intake step 4; scheduled-task prompts carry the register row.
- `skills/ledger-inbox/SKILL.md`: create-gate step 2 (and so Assign) uses the ladder.
- `skills/ledger-doctor/SKILL.md`: check 25 covers edit scope and governed rows.
- `templates/routines/routine-convene-prep.md`, `routine-watchdog.md`: write only as the
  register row; no row, no writes.

Research note, 2026-12-14. Read-only comparison of the agent rules in the owner's Recall
(Operating Rules v1.8, Architecture v1.4.0, the Agents and Agent Log schemas, a sample of
Agents rows, the Billing SOP) against the Ledger 2.0 references and skills. Mechanisms only;
no personal data copied.

Ledger files read: `references/helpers.md`, `dci.md`, `governance.md`, `contracts.md`,
`notion-schema.md` (2.0 databases), `information-architecture.md`, `alerts.md`,
`structure.md` (roll-up section), `skills/ledger-helpers`, `ledger-inbox`, `ledger-setup`.

## The one counterargument to keep in view

Recall is one owner's store; most of its rules say "on the owner's own words" or "ask the
owner". A Ledger venture has several humans and a DCI table. Every port below swaps "the
owner" for "the DCI decider for that node" or "the person in the session". Where that swap
does not work, the row says so.

## Gap table

Has it: yes, partial, no. Scope: generic (every Ledger user) or Avery (specific to Recall or
the owner's setup).

| # | Recall rule or mechanism | Ledger has it? | Scope | Proposed change |
|---|---|---|---|---|
| 1 | Agents register: one row per agent, May write allow-list, deny by default | yes: `helpers.md` "The helper register"; `notion-schema.md` Helpers | generic | none to the shape. Add one sentence to `helpers.md`: "No register row, no writes." |
| 2 | Needs-my-yes list per agent | yes: register field "Needs a yes for" | generic | none |
| 3 | Universal prohibitions written once, not per row: never pay, enter credentials, reply to or forward mail, change schema, delete, put a token or secret in the store; card and account numbers last four only | partial: contract `update` never renames or removes a property; `ledger-intake` refuses to copy credentials and account numbers; tokens never in repo or Notion (`information-architecture.md`). No single list for helpers | generic | `helpers.md`: new section "What no helper ever does" with the full list. `skills/ledger-helpers/SKILL.md` shared steps: new step 0 pointing at it. Register rows never restate it |
| 4 | Live vs unattended. Live = the human asked in this conversation; writes as that harness's row. Unattended = schedule, routine, or started by another agent; writes only as the row id in its prompt; no id, no writes. Unsure = unattended | partial: venture vs personal layers; "a scheduled helper has nobody to interview, so it holds and never promotes" (`helpers.md`); scheduled readout never interviews (`ledger-readout`) | generic | `helpers.md`: section "Live or unattended" with the three rules. `templates/routines/*.md` and the local scheduled tasks created in "Turning helpers on" carry the helper's register row URL in the prompt plus one line: "write only as this row; if this line is missing, write nothing" |
| 5 | Edit scope: live runs may edit any row their May write covers; unattended runs edit only rows they created, unless May write says otherwise | no | generic | `helpers.md` under "Live or unattended". Doctor check 25 extended: flag an unattended `update` log entry on a row whose `create` entry belongs to another helper or a human, unless that helper's May write names the exception |
| 6 | Agent Log: one entry per page created or changed; Entry, Agent, Model, Action, the row, What changed (exact values), Evidence | yes: Helper log (adds Person, Source id, Confidence; Ledger is ahead) | generic | none |
| 7 | Write a turn's or run's log entries in one call, after the page writes; a run names any log write that failed | no | generic | `ledger-helpers` shared step 6: "write the run's log rows together after the row writes; the run's closing summary names any log write that failed." Keep the source-id check before and after each row write (amendments 41, 52); batching applies only to the log rows themselves |
| 8 | Logs are not logged; a turn that changes nothing logs nothing | implicit | generic | one line each in `helpers.md` "The helper log" |
| 9 | Evidence opens "Review because:" when set to review, and names the runner-up | partial: "Review because:" yes; runner-up no | generic | `helpers.md` log table and `notion-schema.md` Helper log Evidence note: "...and names the runner-up candidate" (note text only, not a property change) |
| 10 | Confidence: certain = auto; real candidate = link the best one and set review; low = leave blank | yes: `helpers.md` "The confidence rule" (high, medium, low) | generic | add the link case to the medium row: "for a relation or owner, link the best candidate and set Review; never link two" |
| 11 | Get it right before writing: when a field is uncertain, look further (own store, then the message graph, then approved connectors) before writing | no | generic (sources differ) | `helpers.md`: "Look further before writing": venture repo canon, then the state store, then the recorder and CRM contracts, then any connector the person's Claude has. Only then apply the confidence rule |
| 12 | Never replace a value with older information: the source behind a change must be dated after the value was set | no | generic | `helpers.md` and `ledger-helpers` Meeting intake step 4: before overwriting a field, compare the source's date (meeting date, message time) with the row's last edit or `Forecast by` date. Older source: add it as evidence and set Review; never overwrite. Matters when two people run intake on an old meeting, or a backlog is processed late |
| 13 | No duplicates: look for an existing row before creating one; update it instead | partial: one write per source by source id (`helpers.md`); setup refuses near-match databases. No entity-level check: CRM `contact(email or name)` and `account(name)` are "find or create" | generic | `helpers.md`: "No duplicates" beyond the source id: before any create, search the target by its natural key (Tasks: owner plus subject plus due within N days, the Billing SOP's 5-day window pattern; Contacts: email; Accounts: domain). `contracts.md` CRM table: `account` and `contact` become "find; create only per the people-matching rule" |
| 14 | People matching: email, then phone, then full name plus matching context. High = link. Low (first name, similar name, several candidates) = never link on a guess; live, ask; no match, ask whether to add and what details matter. Unattended: leave blank and park the question | partial: `ledger-inbox` create-gate step 2 matches email, else display name case-insensitively and links on a name alone; `contracts.md` `people(email)`; the hosted bridge exposes no users, so names are the only path there | generic | `contracts.md`: a "People matching" ladder under the state-store and CRM contracts. `ledger-inbox` step 2 and Assign: a display-name-only match is a candidate (link and set Review), never certain. Meeting intake's "new people or accounts": unattended never creates a person from a name alone; parks the question (row 15) |
| 15 | Unattended questions are parked in an Inbox, not asked mid-run | partial: low-confidence notes go to the person's next My Ledger check; held items go to pending | generic | name it in `helpers.md`: unresolved people, ambiguous links and "unsure whether it is X" items from an unattended run go to the launching person's next My Ledger check under a "Questions" heading. No new database |
| 16 | Status rules: done when confident, with evidence; paused and dropped only on the owner's own words; stalled after a stretch of no activity; back to active on material signal | no | generic, with the DCI swap | `helpers.md` and `structure.md`: helpers may set Milestones met and Goals done when confident, evidence logged. Dropped or paused only on the words of the node's DCI decider (Goal change is a flagged DCI type, so a meeting yes counts only under `dci.md`). Re-dated only per the Deadline change row. "Stalled" is a schema change (ranked list) |
| 17 | Linking order and "link the lowest child": the most specific node, never a node together with its own ancestor | partial: Goals is one self-relation tree; nothing says which level a task or log row links to | generic (the Location and property parts are Avery) | `structure.md`: "Link the lowest node that fits; never a node plus its ancestor; roll-up carries it upward." Applies to Tasks, Milestones `On`, Epics |
| 18 | Pages stay clean: no comments on pages, no provenance fields; the log is the record | partial, different by design: Ledger uses mention comments as the push channel (`alerts.md`) and Milestones carry Forecast by and Forecast evidence | generic, narrowed | `helpers.md`: "Comments are for nudges and chases only; provenance goes in the Helper log, never in a comment or a new field." Keep Forecast by and Forecast evidence (they are product data the ladder reads). Open question 1 |
| 19 | Rules, architecture, agent rows, the root page and SOPs change only when the owner directs it live; no unattended run changes them | partial: a new helper is never active until its instructions exist and the operators agree at a convene | generic | `helpers.md`: no helper's May write may include Helpers, Decision types, `docs/governance/` or canon. Changes to them happen only in a live session by the DCI decider (Canon changes and Helpers are escalate-tier). Doctor check 25 flags any helper write to those |
| 20 | Schema is joint: no new fields, databases, renames or removals without the owner's yes | yes: contract `update` never renames or removes; setup never renames; doctor reports drift | generic | add "helpers never add properties or databases" to the row 3 list |
| 21 | Stale content corrected on sight and announced; structure stays joint | partial, different by design: the repo is authoritative content, Notion is authoritative state; the doctor reports drift and asks which is right | generic | none. The Ledger's two-authority rule already decides direction; correcting "on sight" would fight it |
| 22 | An agent on a machine the owner does not control writes through its own integration, owned by the owner and shared only with the root; revoking it is the off switch | yes: venture integration shared only with the Ledger page; isolation checked by doctor check 24 | generic | one line in `helpers.md` "Two layers": "Revoking the venture integration is the off switch for every venture helper." |
| 23 | Scheduled tasks carry their own IDs and one line of the canonical rule in the prompt, and copy nothing else | partial: routine templates exist; they do not carry a register row id | generic | folded into row 4 |
| 24 | Single source with pinned copies: the rules page is canonical; each harness carries a pinned copy; change the source first, bump the version, then the copies | partial: the plugin version is the source; routines read the plugin's files | generic | low value now. Optional: routine prompts print the plugin version they were written under; the doctor flags a routine older than the installed plugin |
| 25 | Every new database gets a one-way relation column on the log | no: Helper log uses a `Row` URL | Avery (Recall's choice) | none. A URL works across every venture's database set without schema churn |
| 26 | Log Action options include status, trash, restore | partial: create, update, forecast, nudge, text, warn, escalate, hold, undo, merge (merge archives a row with no `archive` action) | generic | schema change (ranked list, item 10) |
| 27 | One privileged writer may hold exceptions (trash, create a class of rows), logged | Avery (the specific writer). The generic form: exceptions live on that helper's register row, never in the skill | generic form already true | none |
| 28 | Agents get a People row only if they can be assigned work | no | Avery | none for 2.0.1 |
| 29 | Allow-list audit after the fact | Ledger is ahead: doctor check 25 reads the log against May write | generic | extended by rows 5 and 19 |
| 30 | Billing SOP: "unsure whether it is a bill: create nothing, list it in the run summary"; payee table; routing lookup order | Avery for bills; the "unsure, create nothing, list it" pattern is generic | generic pattern | folded into rows 13 and 15 |

## Ranked changes for 2.0.1 (smallest safe first)

All but the last are text in references and skills; no Notion schema changes.

1. **The "never" list.** `references/helpers.md` new section "What no helper ever does"
   (row 3, plus row 20's "never add properties or databases"); `skills/ledger-helpers`
   shared step 0 points at it.
2. **No row, no writes; live or unattended.** `helpers.md` section with the three rules
   (rows 1, 4); routine templates under `templates/routines/` and the local scheduled
   tasks from "Turning helpers on" carry the helper's register row URL and the one-line
   rule.
3. **Review evidence names the runner-up; link the best candidate.** `helpers.md`
   confidence table and log table; Evidence note text in `notion-schema.md` (rows 9, 10).
4. **Log hygiene.** Batch a run's log rows after its row writes; name failed log writes in
   the closing summary; logs are not logged; nothing changed logs nothing. `helpers.md`,
   `ledger-helpers` step 6 (rows 7, 8).
5. **Never overwrite with older information.** `helpers.md`; `ledger-helpers` Meeting
   intake step 4 (row 12).
6. **People matching ladder.** `contracts.md` (state-store `people`, CRM `contact` and
   `account`); `ledger-inbox` create-gate step 2 and Assign; Meeting intake's new-people
   step (row 14). Behaviour change: a name-only match no longer counts as certain.
7. **No duplicates beyond the source id.** `helpers.md` natural-key search before any
   create; `contracts.md` CRM "find or create" becomes "find; create per the matching
   rule" (row 13). Unattended questions land under "Questions" in the next My Ledger
   check (row 15).
8. **Edit scope and governed rows.** Unattended edits only rows it created; no helper
   writes Helpers, Decision types, governance docs or canon. `helpers.md`; extend doctor
   check 25 in `skills/ledger-doctor` (rows 5, 19).
9. **Status rules and lowest-node linking.** `helpers.md` and `references/structure.md`
   (rows 16, 17).
10. **Schema, needs Avery's yes.** (a) Helper log `Action`: add `status`, `archive`,
    `restore`. (b) Goals and Milestones `Status`: add `stalled`, set only by a helper
    after a configured stretch of no activity, never over paused or dropped. Both are new
    select options on 2.0 databases, so `ledger-setup` Step 3b, `ledger-migrate` and the
    doctor's schema check change with them.

## Open questions for Avery

1. **Clean pages vs comment nudges.** Recall forbids comments on pages; the Ledger's whole
   chase ladder is mention comments. Proposal: keep comments for nudges and chases only,
   and ban provenance comments. Agree?
2. **Name-only owner matches on the hosted bridge.** The bridge exposes no users, so
   display name is the only match there. Downgrading name-only to "candidate" sets Review
   on every gate created through the bridge (Northfield today). Accept that, or keep name-only
   as certain when the name is unique in the venture's `## People` list?
3. **Who may drop or pause.** Recall says "on the owner's own words"; the Ledger proposal
   says "the node's DCI decider", which makes dropping a goal a flagged decision. Right
   for multi-person ventures; for a solo venture it is the same person. Confirm.
4. **Schema item 10:** yes or no to the new Action options and to `stalled`.
