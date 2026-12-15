# Releasing Ledger updates

How a change to the methodology reaches every venture and every person running it. Same
model as NDLC (`ndlc-v2/RELEASING.md`): **every install is a git clone of this repo**
(the owner's install IS the working copy), and skills load from disk on every invocation,
so a pull is a complete update - nothing to reinstall or restart.

## The ritual (every change, no exceptions)

1. Edit the plugin files (any interactive session; the plugin directory is the checkout).
2. Bump `version` in `.claude-plugin/plugin.json` - patch for fixes, minor for doctrine
   or behavior changes, major at a generation boundary.
3. Write the CHANGELOG entry: what shipped AND why (the why is how the next person
   inherits the thought process; owner rulings are cited by date). No em-dashes. Since
   0.11.0 the entry is also user-facing: ledger-doctor check 13 prints every entry between
   a machine's installed version and origin before it offers the pull, so the heading
   line and the first paragraph are what Paul, Reid, and Kira read when prompted.
   Write the first paragraph for them.
4. If `templates/repo/CLAUDE-ledger-block.md` changed, bump its version stamp (first line)
   to the new version in the same commit. A release that does not touch the block leaves
   the stamp alone - it marks the block's own revision, not the plugin's.
5. Mirror the version into `.claude-plugin/marketplace.json`, and on each machine's local
   marketplace (`../.claude-plugin/marketplace.json` beside the install) the doctor
   refreshes it. An install registered under the 1.x name `bdlc` keeps loading: the
   marketplace entry name is the install id.
6. Run `python3 scripts/ledger_check.py --plugin .` and `claude plugin validate .`; both must pass.
7. Commit and push to `main`. Check `git status` first: another session may be
   mid-release with uncommitted edits - never sweep in work you did not do, and take the
   next free version number if one is already claimed in the working tree.

## How updates propagate (pull-based, no push infrastructure)

| Layer | What | Mechanism |
|---|---|---|
| Plugin install (per machine) | skills, templates, references | ledger-doctor check 13: fetch, compare to origin/main, print the CHANGELOG entries between the installed version and origin, prompt to `git pull --ff-only`. Declining writes a 3-day machine-level snooze (`~/.claude/ledger/update-snooze`); a snooze is never broken by a newer release; pulling clears it and refreshes the machine's `plugin version` in `~/.claude/ledger/registry.md`. |
| Venture repo content (per machine) | everything under `docs/`, the config, the logs | `references/sync-discipline.md`: every skill step that commits pushes; ledger-doctor check 15 fails a shared venture with unpushed commits and prompts a pull when behind. |
| Venture-committed copies (per venture repo) | the CLAUDE.md Ledger block, `.ledger/config.md` knobs that gained a field | ledger-doctor check 3 compares the block's stamp against the stamp on the installed plugin's block template (never the plugin version; the two differ whenever a release leaves the block untouched, per step 4 above) and offers a sync; new config knobs are reported with their defaults, never silently added. |
| Optional cloud routines | critic, readout, watchdog prompts | cloned at setup from `templates/routines/`; updated by hand when a template materially changes - note it in the CHANGELOG entry when required. |

Net effect: push once, and every venture offers to bring itself current at its next
doctor run; every machine offers to pull at its next kickoff. Nobody is force-updated
mid-phase.

## Building the plugin is NOT a Ledger venture (inherited ruling, 2026-07-27)

Ledger is the process for building BUSINESSES. It is not the process for building itself.
No phase plan, no PRD, no epics, no critic loop, no Notion venture for the plugin. The
owner is the author, the CHANGELOG is the record. Work directly in the plugin clone on
`main` - no feature branch, no PR, no merge wait. `acevans82-labs/ledger` has no branch
protection precisely so this is allowed.

**The one rule: one plugin session at a time.** If a second session must run, it pulls
before it pushes and takes the next version number. Since 2026-09-28 the plugin lives at
`acevans82-labs/ledger`, a private organization repo, because a personal private repo
refuses read-only grants: every other person holds READ (`gh api -X PUT
repos/acevans82-labs/ledger/collaborators/<login> -f permission=pull`), only the owner can
push, and "one session at a time" is a rule for the owner alone. Branch protection is
not available on a free-plan private repo and is not needed while nobody else has write.

**The multi-machine patch set of 2026-09-28 (0.11.0) went in on a branch with a PR**, at
the owner's explicit request, as the exception that proves this rule: a change touching
every skill after the first shared-venture run deserved a reviewable diff mapped to the
issue that motivated it. The rule above stands for ordinary releases.

**Where plugin work happens.** In a session rooted at the plugin directory, titled
`ledger · <what you are doing>`. Not from a venture thread.

## Feedback from a running venture becomes a release

The expected flow for the first ventures: something in a skill is wrong or missing, the
venture session notes it in one line (what happened, what the skill should have done),
and the fix lands here as its own release with the venture and date cited in the
CHANGELOG. The venture never patches its local copy of a skill; it pulls the release.
