---
name: ledger-vault
description: Private vaults beside a Ledger venture, and the promotion interview that decides what comes out of one. A vault is a private GitHub repo owned by one of its members that references the venture; the venture never references it. Creates a vault (private repo in the creator's own account, invites the other members' GitHub users as admins, writes .ledger-vault.md and the personal ~/.claude/ledger/vaults.md entry, mounts it beside the venture clone), lists my vaults, mounts a vault someone invited me to, and runs the promotion interview over held items. Use when the user says "create a vault", "make a private vault with Paul", "add a vault", "which vaults do I have", "mount the vault Paul invited me to", "review my held items", "what is held", "promote from my vault", or when another skill or helper ends a run that touched a vault or held a meeting.
---

# Ledger-Vault Skill

## Purpose

Let two or more people keep their own goals and documents beside a shared venture without the venture ever knowing the vault exists. Doctrine: `references/vaults.md` (read it before acting). Layout rule: `references/layout.md` (vaults exist only for 2.0-layout ventures).

## Hard rules

1. Never write a vault's name, repo, path or member list into the venture repo, its `.ledger/config.md`, its state store, its Helper log, or a commit message in the venture repo. The only records are the vault repo itself and the creator's and members' personal `~/.claude/ledger/vaults.md`.
2. Never create a repo in someone else's account or organization. The vault is owned by the member running this skill (plan amendment 39).
3. Never guess a GitHub username. A member without one is a to-do printed at the end, with the exact command to run once it is known.
4. Never promote anything without the interview below, and never from a scheduled run.

## Create a vault

1. Confirm the venture: this must run from a 2.0 venture clone (`.ledger/config.md` with `layout: 2.0`). Read `venture_slug` and the repo URL.
2. Ask, in one turn: the vault's short name (default `<venture_slug>-<members' first names>`), its members (from config `## People` plus anyone else), and each member's GitHub username. Unknown usernames are allowed and become to-dos.
3. Check the creator's identity: `gh api user -q .login`. Refuse if `gh` is not authenticated and say how to fix it (`gh auth login`).
4. Create the repo private in the creator's own account: `gh repo create <login>/<vault> --private --description "Private vault for <venture_slug>"`. Never `--public`, never in an organization the creator does not control.
5. Invite each known username as admin: `gh api -X PUT repos/<login>/<vault>/collaborators/<user> -f permission=admin`. Report each result.
6. Clone it beside the venture clone (sibling folder `<vault>`), outside any iCloud-synced path when the venture clone is outside one (`references/sync-discipline.md`).
7. Write the layout from `references/vaults.md` ("Layout of a vault repo"): `.ledger-vault.md`, `docs/goals.md`, `docs/notes/.gitkeep`, `pending/.gitkeep`, `log.md`. Commit and push in the vault repo only.
8. Append to `~/.claude/ledger/vaults.md` (create it if absent, mode 600): `- <vault> | <path> | <repo url> | venture <slug> | members <names> | created <date>`.
9. Report: the vault URL, who was invited, and the to-do list (missing usernames with the exact invite command).

## Mount a vault I was invited to

1. `gh api user/repository_invitations` lists pending invitations; accept the one the person names (`gh api -X PATCH user/repository_invitations/<id>`). Ask first; accepting is the person's call.
2. Clone beside the venture clone; read `.ledger-vault.md` to confirm the venture slug matches.
3. Append the `~/.claude/ledger/vaults.md` line.

## List my vaults

Read `~/.claude/ledger/vaults.md`; for each, say whether the path exists, whether it is behind origin, and how many items wait in `pending/`. Add the count of `~/.claude/ledger/pending/` items.

## The promotion interview

Follow `references/vaults.md`, "The promotion interview", one held item at a time. Sources of held items: each vault's `pending/`, and `~/.claude/ledger/pending/` (items with no vault yet; first ask which vault it belongs in, or whether it is dropped).

- **Nothing**: move the item to the vault's `docs/notes/`, commit in the vault.
- **All of it** or **Part of it**: show the exact text that would be written to the venture, with no vault name and no material the person did not approve. On **Write it**, write through the state-store contract (`references/contracts.md`) under the confidence rule (`references/helpers.md`), as this person, evidence citing only venture-visible sources, and a Helper log row with Action create or update and Source id `promotion:<date>:<n>`. Append to the vault's `log.md` and commit in the vault.

End with one line: how many items came out, how many stayed, how many remain held.

## Called from other skills

ledger-helpers, ledger-convene and the council tether end any run that touched a vault by calling the interview here when a person is present. A scheduled run with nobody present only holds (rule 4) and leaves one line for the next My Ledger check: "N items held for your review."
