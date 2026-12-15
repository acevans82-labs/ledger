#!/usr/bin/env bash
# Smoke tests for the Ledger plugin against the real `claude` CLI.
#
#   tests/smoke.sh                 run every leg
#   SMOKE_TMP=/some/dir tests/smoke.sh   put the throwaway config dirs there
#   SMOKE_SKIP_GITHUB=1 tests/smoke.sh   skip the two GitHub install legs (offline)
#
# Every leg runs with CLAUDE_CONFIG_DIR pointed at a fresh temp dir, so the real
# ~/.claude is never read or written. A leg that hits a login prompt is recorded as
# SKIP; this script never enters credentials.
set -u

REPO="$(cd "$(dirname "$0")/.." && pwd)"
EXPECT_SKILLS="${EXPECT_SKILLS:-36}"
TMP="${SMOKE_TMP:-$(mktemp -d)}"
mkdir -p "$TMP"
PASS=0; FAIL=0; SKIP=0

ok()   { echo "PASS: $1"; PASS=$((PASS + 1)); }
bad()  { echo "FAIL: $1"; FAIL=$((FAIL + 1)); }
skip() { echo "SKIP: $1"; SKIP=$((SKIP + 1)); }

needs_login() { grep -qiE "not logged in|please (log|sign) in|run /login|claude login|authentication required" <<<"$1"; }

fresh_cfg() {
  local d="$TMP/cfg-$1"
  rm -rf "$d"; mkdir -p "$d"; echo "$d"
}

skill_count() { sed -n 's/.*Skills (\([0-9]*\)).*/\1/p' <<<"$1" | head -1; }

command -v claude >/dev/null || { echo "claude CLI not on PATH"; exit 2; }
echo "claude $(claude --version 2>/dev/null)  repo $REPO  tmp $TMP"

# 1. validate --------------------------------------------------------------------
out="$(CLAUDE_CONFIG_DIR="$(fresh_cfg validate)" claude plugin validate "$REPO" 2>&1)"; rc=$?
if [ $rc -eq 0 ] && grep -q "Validation passed" <<<"$out"; then ok "claude plugin validate"; else bad "claude plugin validate (rc $rc)"; echo "$out" | tail -20; fi

# 2. load with --plugin-dir and count skills -------------------------------------
out="$(CLAUDE_CONFIG_DIR="$(fresh_cfg plugindir)" claude --plugin-dir "$REPO" plugin details ledger 2>&1)"; rc=$?
n="$(skill_count "$out")"
if needs_login "$out"; then skip "--plugin-dir details (login needed)"
elif [ $rc -eq 0 ] && [ "$n" = "$EXPECT_SKILLS" ]; then ok "--plugin-dir details: $n skills"
else bad "--plugin-dir details: rc $rc, skills '$n' (want $EXPECT_SKILLS)"; echo "$out" | head -20; fi

# 3. install legs ----------------------------------------------------------------
install_leg() {  # label source
  local label="$1" src="$2" cfg out rc n
  cfg="$(fresh_cfg "$label")"
  out="$(CLAUDE_CONFIG_DIR="$cfg" claude plugin marketplace add "$src" 2>&1)"; rc=$?
  if needs_login "$out"; then skip "$label: marketplace add (login needed)"; return; fi
  if [ $rc -ne 0 ]; then bad "$label: marketplace add $src (rc $rc)"; echo "$out" | tail -5; return; fi
  out="$(CLAUDE_CONFIG_DIR="$cfg" claude plugin install ledger@ledger 2>&1)"; rc=$?
  if needs_login "$out"; then skip "$label: install (login needed)"; return; fi
  if [ $rc -ne 0 ]; then bad "$label: install ledger@ledger (rc $rc)"; echo "$out" | tail -5; return; fi
  out="$(CLAUDE_CONFIG_DIR="$cfg" claude plugin details ledger@ledger 2>&1)"; rc=$?
  n="$(skill_count "$out")"
  if [ $rc -eq 0 ] && [ "$n" = "$EXPECT_SKILLS" ]; then ok "$label: installed from $src, $n skills"
  else bad "$label: details rc $rc, skills '$n'"; echo "$out" | head -10; fi
}

install_leg local "$REPO"
if [ "${SMOKE_SKIP_GITHUB:-0}" = "1" ]; then
  skip "github legs (SMOKE_SKIP_GITHUB=1)"
else
  install_leg github acevans82-labs/ledger
  install_leg old-name acevans82-labs/bdlc   # proves the GitHub rename redirect
fi

# 4. the script's own gates ------------------------------------------------------
out="$(python3 "$REPO/scripts/ledger_check.py" --plugin "$REPO" 2>&1)"; rc=$?
if [ $rc -eq 0 ]; then ok "ledger_check.py --plugin"; else bad "ledger_check.py --plugin (rc $rc)"; echo "$out" | grep -v '^INFO' | head -20; fi

echo "smoke: $PASS passed, $FAIL failed, $SKIP skipped"
[ $FAIL -eq 0 ]
