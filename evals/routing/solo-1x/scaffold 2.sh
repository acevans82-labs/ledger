#!/usr/bin/env bash
# Copy the 1.x (.bdlc/config.md) fixture venture into the run's workspace (the cwd). Needs --scaffold.
set -euo pipefail
here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cp -R "$here/../../fixtures/venture-1x/." .
