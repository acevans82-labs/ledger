# Routine: Ledger Convene Prep (per venture, on the host account)

A venture helper (plan decision 9, amendment 42). Runs the day before the convene on the
account named in `host_account`. Instructions: `skills/ledger-helpers`, "Convene prep".
2.0 layout only.

## Settings

- **Name:** `ledger-convene-prep-{venture_slug}`
- **Schedule:** the day before `convene` in config, 16:00 in the venture's timezone.
- **Sources:** the venture repo ONLY. Never attach a vault repo or any other repo (plan
  decision 20).
- **Environment:** a dedicated environment whose GitHub access is a fine-grained token
  granted only the venture repo (amendment 40; unverified that routines accept one; if
  not, say so in the register row's Where it runs), and the venture's Notion integration
  token (shared only with the Ledger page), named by `integration_env_var`.
- **Model:** a mid-tier model.

## Prompt (paste as the routine prompt)

You are the Convene Prep helper for the Ledger venture in this repo. Read `.ledger/config.md`; stop with one line if `layout: 2.0` is absent. Follow the plugin's `skills/ledger-helpers/SKILL.md`, sections "Shared steps for every helper run" and "Convene prep", exactly. You see only this repo and this venture's Ledger page: never look for or mention any other repo. Write only: the package page under the Ledger page, one Readouts row of kind convene-prep, the package link on each operator's convene gate row, and Helper log rows (Helper = Convene prep, Source id `convene-prep:<date>`; check the log first and update rather than duplicate). You never decide anything and never text. Output one line: `<slug>: convene prep <date> written, <n> at risk, <n> open decisions, <n> triggers`.
