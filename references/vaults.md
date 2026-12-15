# Ownership, groups and vaults

How several people share one Ledger without sharing everything. Plan decisions 13 to 20,
amendments 38, 39, 43, 50. The skill is `ledger-vault`.

## Ownership and the per-person view

Every node in the goal tree has one owning seat and an Owner person
(`references/structure.md`). A person's view is everything they own, everything that
waits on them, and everything whose forecast moved because of something they own:

- **My Ledger** (Notion view and the My Ledger check): nodes and milestones I own, sorted
  by due, with forecast; gates waiting on me (the ledger-inbox count); rows of mine in
  review.
- **What I owe**: open gates and tasks where I am Owner; consultations DCI says I owe
  before a decision.
- **What moved**: forecasts on my nodes changed since my last check, with the cause.

Nobody's view is filtered by seniority. A person sees the whole shared Ledger; what they
do not see is other people's vaults.

## Groups

A group is a named list of people, not a level (decision 13). A senior person can be
outside a group. Groups live in `docs/canon/org.md` and on Seats. Groups decide who is
consulted or informed as a set ("the Northfield partners"), and who is invited to a vault. A
group is never named after a vault and never implies one exists.

## Vaults

A vault is a private GitHub repo with its own goals and documents, mounted beside the
venture repo on its members' machines (decision 14).

**The direction rule (decision 15).** The venture never references a vault. The vault
references the venture. Concretely:

- the vault repo's `.ledger-vault.md` names the venture repo and slug;
- the venture repo, its config, its state store, its logs and its Helper log never name a
  vault, a vault repo, or a vault member list (amendment 39);
- each member's machine lists their vaults in `~/.claude/ledger/vaults.md` (path, repo,
  venture slug, members). That file is personal and never committed anywhere.

This is what lets two people keep a vault the owner does not know about.

**Ownership (amendment 39).** The vault repo is owned by the member who creates it, in
that person's own GitHub account or an organization they control; the other members are
added as admins. It lives where its members control access, never inside a workspace
someone else owns. A missing GitHub username is a to-do for the creator, never a guess.

**Layout of a vault repo:**

```
.ledger-vault.md        venture slug, venture repo URL, members, created by, date
docs/goals.md           the vault's own goals (may point at venture node ids)
docs/notes/             documents, meeting notes, drafts
pending/                held items waiting for the promotion interview
log.md                  what was promoted, when, by whom
```

**Northfield starts with two (decision 17):** Avery and Paul (their side of the partnership), and
Jon and Mira. Each is created by one of its members on their own machine.

## What a run can see

A helper or council run sees what the person who launched it can see (decision 18): the
venture, plus that person's vaults. Venture helpers on a host account see only the
venture repo and the venture's state store (decision 20, amendment 40).

## Nothing leaves a vault by itself

1. A run never writes vault content into the shared Ledger (decision 18).
2. Anything a helper produced that touched a vault is **held**: one vault, into its
   `pending/`; several or none, into `~/.claude/ledger/pending/` on that machine
   (amendment 50).
3. A meeting that did not include every operator and was not marked shared is held the
   same way, under its convener (amendment 38).
4. A scheduled run has nobody to ask, so it holds and stops. It never promotes.

## The promotion interview

Run at the end of a council run, a meeting intake or a text digest that touched a vault,
and whenever a person says "review my held items". Short, one item at a time:

1. Show the held item in one or two lines, with where it came from.
2. Ask: "Does any of this come out to the shared Ledger?" Buttons: **Nothing**, **All of
   it**, **Part of it** (the person says which part, in their words).
3. For anything coming out: show exactly the text that will be written to the venture,
   stripped of the vault's name and of anything the person did not approve. Ask once
   more: **Write it** or **Change it**.
4. Write it under the confidence rule (`references/helpers.md`) as that person, with
   evidence that cites only venture-visible sources. The vault's `log.md` records the
   promotion; the venture records nothing about where it came from beyond "reported by
   <person>".
5. **Nothing** clears the item to the vault's `docs/notes/`.

The distillation helper (planned) may suggest promotions. It never promotes.

## Meetings

- A venture meeting with every operator present is not in a vault; its intake writes to
  the venture under the confidence rule (decision 19).
- A meeting the convener marks private goes to that vault, and its intake runs the
  promotion interview.
- Any other meeting (some operators, not marked) is held under amendment 38 until its
  convener answers the interview.
