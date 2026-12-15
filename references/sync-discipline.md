# Sync discipline: nothing is real until it is on origin

How a venture's content and state stay identical across every machine that runs it. Every
skill that writes to the venture repo obeys this file; the venture's CLAUDE block carries a
short copy under "Sync discipline"; ledger-doctor check 15 enforces it. Owner ruling
2026-09-28, from the Harbor Lane run (acevans82-labs/ledger issue #1, item 1).

## Why this file exists

Fifty commits of intake, Stage 0, Stage 1, canon, governance, and a Board pass sat unpushed
on the mentor's machine for four weeks. No skill step said "push", the CLAUDE block did not
say it, and the doctor did not check it. The second machine cloned an empty template and
its doctor concluded discovery had never happened. Every document existed; none of it was
real to anyone but one laptop. The repo is the venture's memory only when origin holds it.

## The five rules

1. **Pull at session start.** The first git act of any session that claims a venture is
   `git pull --ff-only origin main`. A pull that cannot fast-forward (the branch diverged,
   or the tree is dirty) stops the session at that line: say what is on each side, and
   never start a stage on a checkout that is behind or forked.
2. **Push after every commit.** A step that commits is not finished until
   `git push origin main` has returned. At minimum this happens at every stage boundary
   (intake landed, Stage 0 sketch, Stage 1 transcript, Stage 2 canon, Stage 3 plan, every
   PRD, every epic prompt set, every acceptance, every closeout, every replan) and at every
   Notion state write. "I will push at the end of the session" is the failure this file
   was written against.
3. **Mirror Notion in the same step.** A Notion state write and its repo commit-and-push
   are one step. A skill never flips a Notion state and leaves the matching file
   uncommitted, and never commits a file whose state change has not landed in Notion.
   Repo-only ventures skip the Notion half with the standard loud warning.
4. **Venture artefacts live in exactly two places:** under the venture's Ledger page in
   Notion, or in the venture repo. Never in anyone's personal Notion space, a desktop
   folder, a chat thread, or a spreadsheet nobody committed. A homework table the operator
   builds in their own Notion is invisible to the bridge and to every other machine; it
   goes under the Ledger page (`references/information-architecture.md`, "The operator's
   space").
5. **One canon editor at a time.** Canon and governance files are edited by one machine
   in one sitting; the session that opens a canon-editing stage says so in its first turn
   ("editing canon on Avery's machine; Kira's machine pulls before its next stage"). A
   second machine that wants to edit canon pulls first and finds the tree clean; a
   conflict in `docs/canon/` is resolved by reading both sides with the humans, never by
   `--theirs` or `--ours`.

## The commit-and-push step (the block every skill runs)

When a skill step says "commit and push", it runs exactly this, in order, and reads every
line of output:

```
git status --short
git add <every file this step wrote, by name>
git commit -m "<venture> · <skill> · <what landed>"
git push origin main
git status -sb
```

- `git status --short` comes first, always, and is READ: any file ending in ` 2.md`, any
  directory ending in ` 2`, or any name containing `conflicted copy` is an iCloud or
  sync duplicate and is never staged (see "The iCloud guard"); any file the step did not
  write is named to the human before it is staged.
- Files are staged by name. `git add -A` is allowed only after `git status --short` was
  printed in the same turn and the whole list was read; a skill never runs `git add -A`
  blind.
- The final `git status -sb` must read `## main...origin/main` with no `[ahead N]`. An
  `[ahead N]` after the push means the push failed silently; say so and retry.
- A rejected push (`! [rejected]`, non-fast-forward) means another machine pushed first:
  run `git pull --rebase origin main`, resolve any conflict with the human, push again,
  and say in one line which files the other machine had changed.
- No network: the commit lands, the step reports "committed, NOT pushed, origin
  unreachable", and ledger-doctor check 15 carries the debt until the next push. The stage
  boundary is still not crossed until the push succeeds.

## The iCloud guard

macOS with iCloud "Desktop and Documents" sync on rewrites files under `~/Documents` and
`~/Desktop` behind git's back: it creates ` 2.md` duplicates when two machines edit, drops
`(conflicted copy)` files, and can evict a file to the cloud so the checkout reads as
missing. A git checkout under either folder on such a Mac is a slow-motion corruption.

- **Detection:** the directory
  `~/Library/Mobile Documents/com~apple~CloudDocs/Documents` exists on a Mac with the sync
  on. Skills check for it with `test -d`, never by asking.
- **Default clone path:** `~/Ventures/<slug>`. ledger-setup's second-machine path and its
  first-run repo item both default there (0.11.0; earlier releases said
  `~/Documents/Ventures/<slug>`, which is where Harbor Lane's mentor clone lives; that
  clone is grandfathered, warned about at every doctor run, and moved when the mentor
  chooses).
- **The warning:** when the chosen or existing path is under `~/Documents` or `~/Desktop`
  and the detection directory exists, setup, onboarding, and the doctor say so in one
  line with the move: `git clone <repo> ~/Ventures/<slug>` fresh (never `mv` a live
  checkout out of an iCloud folder; a fresh clone from origin is the whole point of rule
  2), then the registry row and `local_path` are updated to the new path.
- **The repo template's `.gitignore`** (`templates/repo/gitignore.md`) carries
  `* 2.*`, `* 2/`, and `*conflicted copy*` so a duplicate that appears anyway can never
  be committed.

## What the doctor checks (check 15, quick mode included)

`git fetch origin`, then: the current branch tracks `origin/main`; `git log
origin/main..HEAD` is empty (no unpushed commits); `git log HEAD..origin/main` is empty
(not behind); the tree is clean of duplicates. A shared venture (two or more people in
`## People`) with unpushed commits is NOT READY with the commit-and-push block as the fix.
Behind origin prompts `git pull --ff-only origin main`. A solo venture reports the same
findings as YELLOW.
