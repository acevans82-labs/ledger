# The Ledger 2.0: overnight build report

Built 2026-12-14 into 2026-12-15. **Outcome: 2.0.0 released.** All four release guardrails
passed, so the branch was merged to main, tagged, released, and the repo renamed.

- Release: https://github.com/acevans82-labs/ledger/releases/tag/v2.0.0
- Repo (renamed from `bdlc`, still private): https://github.com/acevans82-labs/ledger
- Plan of record with the critic's amendments 33 to 53: `docs/ledger-2.0-plan.md`
- Council engine 1.4.0 (the tether, council side): https://github.com/acevans82-labs/council/releases/tag/v1.4.0 (PR https://github.com/acevans82-labs/council/pull/6)

## The guardrails (plan decision 29, made checkable by amendment 45)

| Guardrail | Result | How it was checked |
|---|---|---|
| Plugin validates | pass | `claude plugin validate .` passes. The plugin also loads from disk with all 36 skills (`claude --plugin-dir ... plugin details ledger`). |
| Doctor checks pass on a scratch venture | pass | `scripts/ledger_check.py --venture` on a scratch 2.0 venture: no ERROR. Negative tests fail as they should: a 1.x layout is detected, a vault name leaked into the venture is an ERROR, and a wrong operator count is an ERROR. Notion side: the seven 2.0 databases were built from the schema in a scratch page in your own Notion, outside Recall, then seeded. The doctor's queries returned what they should: the forecast ladder picks the high-confidence miss and skips the medium one under review, the source-id dedupe lookup finds exactly one row, and the four day-one helpers are in the register. |
| One critic pass on the spec, clean | pass | A fresh critic agent ran before any building. It found 3 blockers and 10 majors; 21 amendments (33 to 53) closed them over three rechecks, and the final verdict was clean. |
| One skill-conflict check, clean | pass | A fresh agent found 10 trigger overlaps, several dating from 0.12.0. All 10 were fixed and the recheck verdict was clean. `ledger_check.py --plugin` also fails on any duplicate trigger phrase. |

## What shipped

- **Rename.** Plugin, 15 skills, config paths (`.bdlc/` to `.ledger/`, `~/.claude/bdlc/` to `~/.claude/ledger/`), templates and references. The `bdlc-*` names stay one release as user-only aliases. `bdlc-critic` and `bdlc-readout` stay model-callable by exact name because 0.12.0 cloud routines call them.
- **Live ventures are safe on pull** (amendments 44, 48, 53; `references/layout.md`). Every skill and the watchdog read `.ledger/` first and `.bdlc/` second, and run 0.12.0 behavior on a 1.x venture. The 1.x trigger phrases still work. Verified: an install registered under the old name `bdlc` still validates and loads, because the marketplace entry name is the install id.
- **Structure** (`references/structure.md`): seats and roles, goal tree, bets, projects, milestones with forecasts, dependencies and roll-up, scenarios, review state. Seven new Notion databases and five new canon templates.
- **DCI** (`references/dci.md`) replaces DIC and RACI on 2.0 ventures. It adds the decision-type table, overrides, the convene script, and the meeting-yes rule.
- **Helpers** (`references/helpers.md`, `skills/ledger-helpers`): register, log, confidence rule, one write per source, and the four day-one helpers: My Ledger check, Meeting intake, Text digest, Convene prep. Planned helpers are backlog rows.
- **Forecast ladder:** a new step in the account watchdog (`templates/routines/routine-watchdog.md`, step 6b), separate from the gate ladder, which is unchanged.
- **Vaults** (`references/vaults.md`, `skills/ledger-vault`): creation, mounting, the promotion interview, and hold rules.
- **Contracts** (`references/contracts.md`): Notion, Granola, Attio and Notion-CRM are mapped. ClickUp, Avoma and Salesforce are listed, not built.
- **Onboarding choices** in ledger-setup (`references/onboarding.md`). A solo venture is asked none of them.
- **Hosted bridge** wired in as `notion_mode: hosted-bridge` (`references/information-architecture.md`).
- **Council tether:** `skills/ledger-council` plus the council's `skills/tether` in engine 1.4.0.
- **New skills:** ledger-convene, ledger-scenarios, ledger-migrate. The doctor gains checks 20 to 26, and check 13 now says "you have lost access to the repo" instead of going silent (decision 31). New `scripts/ledger_check.py`.

## What was cut

Nothing. Attio CRM, text digest and convene prep are all in, and so is scenario planning.

## What is unproven (be skeptical of these)

- **No multi-operator venture has ever run end to end. Northfield is the first proof.** Everything above is skill instructions plus schema. None of it has run against a real meeting, a real convene or a real second person.
- **The helpers have not run live.** Meeting intake, the text digest and convene prep have not touched a real recording or thread. The watchdog's forecast step 6b has not run on a schedule. The scratch test proved only the data shapes and the selection queries.
- **ledger-migrate has never run**, not even on a scratch 1.x venture with Notion. It is written to show its plan and wait for a yes.
- **Granola prep notes are private to the convener.** I checked this in the connector's own description: an upcoming meeting can take prep notes, but only the convener sees them. So convene prep also writes a state-store page and links it from the invite.
- **Message access for the text digest** is unknown for each operator. Without a messages connector the helper says so and stops.
- **Per-routine GitHub token isolation:** unverified that a cloud routine can carry a fine-grained token limited to the venture repo (amendment 40). The doctor reports UNVERIFIED rather than green.
- **The hosted bridge:** nothing was deployed. Your checkout is on branch `claude/phase-4-bridge-builder`, ahead of its `main`; which branch Vercel serves was not checked. The bridge's tools do not expose Notion users, so owner matching falls back to display names there.
- **Other people's cloud council rounds** fetching the now-private engine: not checked.
- **The council repo already failed `claude plugin validate` before this build:** the `agents` field in its `plugin.json` must end in `.md`. I left it alone and shipped 1.4.0 on top. It is worth a patch release.

## What you must do by hand

1. **GitHub usernames** for Jon, Mira and the bootcamp attendees, before Northfield's setup. Vault invites and plugin read access both need them. Mira's surname is also still open.
2. **Repo access mismatch (listed, not fixed, as you asked).** Six people can read the council engine but not the workspace template. Two (AsyncScripter, operator-three) can read the template but not the engine. Engine collaborators: https://github.com/acevans82-labs/council/settings/access . Template: https://github.com/acevans82-labs/council-workspace/settings/access
3. **Plugin access after the rename.** Collaborators carried over with the rename. Check the list here: https://github.com/acevans82-labs/ledger/settings/access
4. **Northfield's Notion bridge destination.** Jon creates an internal integration in his workspace and shares only the Northfield Ledger page with it. The token reaches you by password manager. You add `BRIDGE_WS_NCR` to the Vercel project `notion-bridge` (https://vercel.com/dashboard , then the project's Settings, then Environment Variables) and redeploy. Then you and Paul each add the custom connector in claude.ai: https://claude.ai/settings/connectors
5. **Venture-helper token for Northfield.** Mint a fine-grained GitHub token limited to the Northfield venture repo for the convene-prep routine: https://github.com/settings/personal-access-tokens/new
6. **Update this council workspace to engine 1.4.0.** Its doctor is offering it now (exit 3). Run it from my-council:

```bash
python3 engine/scripts/check_update.py --apply && git add engine && git commit -m "engine 1.4.0" && git push
```

7. **Delete the scratch Notion area** when you have looked at it: https://app.notion.com/p/00000000000000000000000000000000 (a private draft, outside Recall).
8. **Optional:** pick a license for the plugin. The directory profile flags its absence; it does not matter for a private plugin.

## Constraints kept

Nothing was written to any live venture's Notion, to Recall, or to any Brightwater system. No `engine/` folder was edited. No one was invited. No tokens or secrets went into any repo. The term the plan bars from every file appears in none: `ledger_check.py` scans for it, and its own patterns are built from character codes so the script does not contain it either. No em dashes or emojis appear in what was written. NDLC was not touched, and it holds no references to `.bdlc`, so migration cannot break it.
