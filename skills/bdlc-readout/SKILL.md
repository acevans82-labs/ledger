---
name: bdlc-readout
description: Old name for ledger-readout, kept until 2.1 so 0.12.0 cloud routine prompts that name bdlc-readout explicitly still resolve. Use only when a prompt or the user names bdlc-readout exactly; for anything else use ledger-readout.
---

# bdlc-readout (alias)

BDLC is now the Ledger. This name is an alias for one release.

Do exactly what the `ledger-readout` skill says, with the same arguments the user gave here. Before you start, tell the user in one line: "bdlc-readout is now ledger-readout; the old name goes away in 2.1."

If this venture still has `.bdlc/config.md` and no `.ledger/config.md`, also offer the migration once: "This venture is still on the 1.x layout. Say `migrate to the ledger` when you are ready (ledger-migrate); nothing changes until you do."
