---
name: ledger-migrate
description: Move a live 1.x (BDLC) venture onto the Ledger 2.0 layout, only when its operator asks. Shows the full plan first and waits for a yes; then moves .bdlc/ to .ledger/ in the repo, carries the config forward and adds the 2.0 section (asking the onboarding choices for multi-operator ventures), syncs the CLAUDE and README blocks, moves the personal ~/.claude/bdlc/ files, creates the 2.0 Notion databases beside the existing ones (probe first, never rename or remove), seeds seats, the default DCI rows, the helper register and the base scenario, regenerates raci.md as the DCI table, seeds the goal tree from goals.md with phases as projects, and rewrites the venture's critic and readout routine prompts and the account watchdog from the 2.0 templates. Use when the user says "migrate to the ledger", "migrate this venture", "upgrade to ledger 2.0", "move this venture to 2.0", or answers the doctor's migration offer.
---

# Ledger-Migrate Skill

## Purpose

2.0 ships into live ventures without changing them (`references/layout.md`). This skill is the one way a venture moves to 2.0, and it runs only on its operator's request (plan decision 30): never from a doctor, a routine, or another skill's flow, and never on a venture whose operator is not the person at this keyboard.

## Preconditions (stop and say which failed)

1. This repo is on the 1.x layout (`.bdlc/config.md`, no `.ledger/`), or half-migrated (`.ledger/` without `layout: 2.0`; resume from the first unfinished step).
2. The person at this keyboard holds the operator role in config (the `machines:` line). A mentor-only seat may run it only with the operator's typed yes in this session.
3. ledger-doctor check 15 is green (no unpushed commits, not behind). Migration on a stale checkout is refused.
4. The venture's Notion path answers (doctor check 4).
5. No other migration of this venture is in flight (no open branch or commit titled "migrate to the Ledger 2.0" on origin).

## Step 1: Show the plan, wait for yes

Print, in one screen, the backup that will be taken first (Step 1b), then exactly what will change: the repo file moves, the config additions, the Notion databases to be created (names), the seeds, the docs regenerated (`raci.md`, a new `goal-tree.md`, `org.md`, `scenarios.md`, `helper-register.md`), the routines rewritten, and what does NOT change (every 1.x database and row, every epic, every gate, the decision log history). Buttons: **Migrate now**, **Not yet**. Not yet writes nothing.

## Step 1b: Back up first (2.0.2)

Before any write, keep a copy of the venture exactly as it was:
1. **Repo:** tag the current commit `pre-ledger-2.0` and push the tag (`git tag -a pre-ledger-2.0 -m "before migrating to the Ledger 2.0" && git push origin pre-ledger-2.0`). A tag already there is kept, never moved; if it does not point at the current HEAD, say so and add a dated tag `pre-ledger-2.0-<date>` as well.
2. **Notion:** the **workspace owner** takes this copy, because only they have a private page in that workspace to keep it under. Duplicate the page that holds the venture's databases (the BDLC page; its databases come along and relate to each other inside the copy), wait for it to fill, rename it `<display_name> BDLC backup <date> (read only)`, move it under a private page of the owner's that no guest is shared on, and open its Share panel to check only the owner is listed before saying it is done. When the owner is running the migration through the official connector, do it with `notion-duplicate-page` and the move call; otherwise (the operator or a mentor is a guest, or only the bridge reaches the venture) ask the owner to do it in Notion (the page's menu, Duplicate, then Move to) and paste the copy's link. Write `backup_page_id` into config `## Notion` in Step 2. Notion's page history is a further fallback on paid plans, not a substitute.
3. Say both in one line each. The backup is the operator's to delete after the first convene on 2.0; the doctor never deletes it.

## Step 2: Repo layout (one commit)

1. `git mv .bdlc .ledger`. Inside `.ledger/config.md`: rename the key `bdlc_page_id` to `ledger_page_id` (same value); keep every other key and value. Append the `## Ledger 2.0` and `## Forecast ladder` sections from the plugin's `templates/repo/.ledger/config.md` WITHOUT the `layout: 2.0` line. That line is written in Step 5, after the Notion seeds and the docs exist, so a crash anywhere before it leaves `.ledger/` without `layout: 2.0`: the half-migrated state precondition 1 resumes from (verified 2026-12-15 on a copy of a live venture: writing it here made the doctor report four missing canon files mid-migration).
2. Onboarding choices: solo writes the defaults silently; multi-operator asks the questions in `references/onboarding.md` (vault creation runs ledger-vault and leaves nothing in the venture).
3. CLAUDE block and README block: replace with the 2.0 templates (`templates/repo/CLAUDE-ledger-block.md`, `README-ledger-block.md`), keeping the venture-specific lines.
4. Commit "migrate to the Ledger 2.0: layout" and push (`references/sync-discipline.md`).

## Step 3: Personal files (this machine)

Copy `~/.claude/bdlc/registry.md` and `update-snooze` to `~/.claude/ledger/` when the target is absent; leave the originals for other ventures still on 1.x. Each other person's machine does this on its own next doctor run (check 8 reads either).

## Step 4: Notion (2.0 databases beside the 1.x ones)

`templates/notion/workspace-setup.md` Step 3b, through the venture's Notion path: probe each title first, create only what is absent, add relations after both sides exist, write ids into config. Also add the options `watchdog`, `helper` and `convene` to the 1.x Tasks database's `Source` select (ALTER the select listing every existing option plus the three; the connector refuses an unknown option, so the watchdog's rung-4 gate row fails without them), add `convene-prep` to the Readouts database's kind select (`Readout` or `Kind`, whichever it has; Convene prep's row fails without it), and write every new database id into config `## Notion` (`seats_db`, `goals_db`, `milestones_db`, `scenarios_db`, `decision_types_db`, `helpers_db`, `agent_log_db`, each with its data source id in a comment). The watchdog reads these keys.

Resolve people before seeding: for every name in `## People`, find their Notion user (`notion-get-users`, or `API-get-users` on the raw bridge; page guests count). Person fields take only a resolved user. A person who does not resolve is left blank on every row, the row's Review is checked, and the Step 7 report names them. (A live 1.x venture can have a blank Operator on its Ventures row; do not copy that blank as an answer.)

Then seed:
- **Seats:** the root seat (the venture) held by the operators; one seat per other person in `## People` with their roles, reporting to the root. This holds for a solo venture too: mentor and investor seats on other people exist so DCI rows can name them, and they do not make the venture multi-operator (amendment 33).
- **Decision Types:** the three tier rows from config's tier knobs (`references/dci.md`, "The tiers become default rows") with their deciders, Relocked blank. Solo stops there (amendment 33: no convene fills the rest). Multi-operator also gets the named types of `templates/canon/dci.md` with their flag and a blank Decider, filled at the first convene. Notion holds exactly the rows `raci.md` shows with a Decider or a blank to fill; the watchdog's rung 4 uses a "Deadline change" row when one exists and otherwise falls through to the parent node's owner, then the mentor.
- **Goals:** one goal row per goal in `docs/canon/goals.md` whose section is a year horizon (Horizon: "1 year" -> 1 year; "3 to 5 years" or "3 years" -> 3 years; "10 years" -> 10 years; any other year span -> the nearest, Review checked). Sections dated in days or by a named check (30 days, 90 days, a pivot check, a phase gate) are not goals: each countable line in them becomes a Milestone (below) with that section's date as Due. One project row per phase in `docs/phase-plan.md`'s Phases table (Level project, Parent = the 1-year goal, Depends on = the previous phase's project), with the Phase relation set when a Phases row exists in Notion and left blank when it does not (a 1.x venture can keep phases only in the repo; verified 2026-12-15), and one bet row per assumption the investment or impact thesis leans on (Assumption id set, kill line from the thesis's kill criteria where stated, else blank and Review checked). Owner = the operator until the convene assigns seats. Epics stay where they are, linked to their phase's project.
- **Milestones:** one per phase gate metric with a target and a date (Measure, Proof source = the metric's source, Due = the metric's own date when the gate table gives one, else the phase target end), plus the dated countable lines from goals.md above, Forecast blank. Owner = the owner seat's resolved holder.
- **Helpers:** the day-one rows (`references/helpers.md`, "Day-one helpers"), Status planned until each person turns theirs on; a **Claude (live sessions)** row (Where it runs personal, Status active; every skill run in a session logs as it); a **Watchdog** row (Where it runs venture, Trigger "the account watchdog routine, step 6b", May write `Tasks` (escalation gate rows, Source watchdog), `Agent log`, `others: Milestones.Ladder rung`, `others: Milestones.Ladder since`; the day-one rows carry the `others:` fields `templates/canon/helper-register.md` gives them), Status active, because the watchdog logs as it; and, for a multi-operator venture only, the backlog rows (Status planned).
- **Scenarios:** Base from canon; Up and Down offered via ledger-scenarios afterwards.

Every seeded row is plain state written by the operator's own migration, and like every agent write it is logged: one Agent log row per row or page created or changed, written in one batch after Step 4's writes, as the register row `Claude (live sessions)` with Person = the operator.

## Step 5: Docs regenerated (one commit)

- `docs/governance/raci.md`: regenerated as the DCI table from `templates/canon/dci.md` with the default tier rows; the 1.x content is preserved in git history and summarised in the revision log line "migrated from DIC (or RACI) on <date>".
- New: `docs/canon/org.md`, `docs/canon/goal-tree.md` (mirroring the seeds), `docs/canon/scenarios.md` (Base), `docs/canon/helper-register.md`.
- Decision log entry: "Migrated to the Ledger 2.0", tier decide-and-inform, decided by the operator.
- Append `- layout: 2.0` as the last line of `.ledger/config.md` (the switch that turns on 2.0 behavior; see Step 2).
- Commit "migrate to the Ledger 2.0: docs" and push.
- Run `python3 <plugin>/scripts/ledger_check.py --venture .` and fix anything it reports before Step 6.

## Step 6: Routines

- The venture's critic and readout routines (if any): show the new prompts from `templates/routines/` and ask before replacing each (RemoteTrigger update); the 0.12.0 prompts keep working until replaced.
- The account watchdog: the 2.0 template reads both layouts, so update the account's watchdog prompt once (ask first). Other ventures on 1.x are unaffected by the new prompt.
- Multi-operator: offer the convene-prep routine on the `host_account` (`templates/routines/routine-convene-prep.md`).

## Step 7: Close

Run ledger-doctor in full. Report what changed, what was skipped, and the next steps: multi-operator ventures get the first-convene gate rows (ledger-setup item 19); each other person runs "run the doctor" on their machine and "turn on my helpers".

## Undo

Before Step 4: `git revert` the layout commit and push. After Step 4: the same, plus the 2.0 databases stay in Notion, unused and harmless (never deleted by this skill; deleting is the owner's choice in Notion). Say this before the yes in Step 1.

## Install id

An existing install registered as `bdlc` keeps loading after the pull (the marketplace entry name is the install id; verified 2026-12-14 with `claude plugin validate`). Re-registering under `ledger` is optional and not part of this skill; 2.1 will offer it.
