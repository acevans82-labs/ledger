---
name: bdlc-critic
description: Old name for ledger-critic, kept until 2.1 so 0.12.0 cloud routine prompts that name bdlc-critic explicitly still resolve. Use only when a prompt or the user names bdlc-critic exactly; for anything else use ledger-critic.
---

# bdlc-critic (alias)

BDLC is now the Ledger. This name is an alias for one release.

Do exactly what the `ledger-critic` skill says, with the same arguments the user gave here. Before you start, tell the user in one line: "bdlc-critic is now ledger-critic; the old name goes away in 2.1."

If this venture still has `.bdlc/config.md` and no `.ledger/config.md`, also offer the migration once: "This venture is still on the 1.x layout. Say `migrate to the ledger` when you are ready (ledger-migrate); nothing changes until you do."
