#!/usr/bin/env bash
# Copy the 2.0 (.ledger/config.md, layout: 2.0) fixture venture into the run's workspace (the cwd). Needs --scaffold.
set -euo pipefail
here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cp -R "$here/../../fixtures/venture-2x/." .
