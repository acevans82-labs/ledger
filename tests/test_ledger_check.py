"""Unit and cross-file tests for scripts/ledger_check.py and the plugin tree.

Stdlib plus pytest only. Run from the repo root:  python3 -m pytest tests -q

Banned terms are built from character codes, as the script does, so this file never
contains them and the plugin's own banned-terms scan stays clean.
"""
import importlib.util
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parent.parent
SCRIPT = REPO / "scripts" / "ledger_check.py"

_spec = importlib.util.spec_from_file_location("ledger_check", SCRIPT)
lc = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(lc)

# Banned terms, from character codes (never literal in this file).
RETIRED = "".join(map(chr, [119, 97, 116, 99, 104, 101, 114]))  # the retired helper word
RETIRED_STEM = RETIRED[:-2]  # the root word, which helper_word may not contain
BARRED = "".join(map(chr, [103, 111, 100])) + " " + "".join(map(chr, [109, 111, 100, 101]))
BARRED_JOINED = BARRED.replace(" ", "")
EM = chr(0x2014)

RENAMED = ["acceptance", "closeout", "coach", "critic", "discovery", "doctor", "inbox",
           "intake", "readout", "replan", "reporting", "scoping", "setup", "solo", "validate"]


@pytest.fixture(autouse=True)
def _reset_findings():
    lc.findings.clear()
    yield
    lc.findings.clear()


def run(fn, *args, capsys):
    fn(*args)
    out = capsys.readouterr().out
    return out, list(lc.findings)


def lines(out, level):
    return [l for l in out.splitlines() if l.startswith(level + ":")]


# ======================================================================= venture fixture

FILLS = {
    "- workspace: <notion workspace name that holds the Ledger page>": "- workspace: Test Workspace",
    "- host_account: <whose cloud account runs the venture helpers>": "- host_account: Test Host",
    "- convene: weekly, <day>": "- convene: weekly, Monday",
    "- <name>: <operator|mentor|investor[,...]>, notify: <channels>": "- Ana: operator, notify: notion",
    "- <name>: mentor, notify: notion": "- Ben: mentor, notify: notion",
    "- <name>: investor, notify: notion": "- Cy: investor, notify: notion",
}


def config_text():
    text = (REPO / "templates/repo/.ledger/config.md").read_text(encoding="utf-8")
    for old, new in FILLS.items():
        assert old in text, f"template changed; fixture fill not found: {old}"
        text = text.replace(old, new)
    for k in lc.V2_DB_KEYS:
        text = set_key(text, k, "00000000-0000-0000-0000-000000000000")
    return text


def set_key(text, key, value):
    """Replace '- key: ...' (first occurrence); value None deletes the line."""
    rx = re.compile(rf"^- {re.escape(key)}:.*$", re.M)
    assert rx.search(text), key
    return rx.sub("" if value is None else f"- {key}: {value}", text, count=1)


def make_venture(tmp_path, cfg=None, layout_dir=".ledger", claude=True, canon=True):
    root = tmp_path / "venture"
    root.mkdir()
    d = root / layout_dir
    d.mkdir()
    (d / "config.md").write_text(config_text() if cfg is None else cfg, encoding="utf-8")
    if claude:
        block = (REPO / "templates/repo/CLAUDE-ledger-block.md").read_text(encoding="utf-8")
        (root / "CLAUDE.md").write_text("# Venture\n\n" + block, encoding="utf-8")
    if canon:
        for rel in lc.V2_CANON:
            p = root / rel
            p.parent.mkdir(parents=True, exist_ok=True)
            src = REPO / "templates/canon" / Path(rel).name
            p.write_text(src.read_text(encoding="utf-8") if src.exists() else "# x\n", encoding="utf-8")
    return root


def venture(root, capsys, vaults=None):
    return run(lc.check_venture, root, vaults, REPO, capsys=capsys)


# ----------------------------------------------------------------------- layout (check 20)

def test_template_venture_is_clean(tmp_path, capsys):
    out, f = venture(make_venture(tmp_path), capsys)
    assert "INFO: layout: 2.0" in out
    assert "ERROR" not in f and "WARN" not in f, out


def test_no_config_at_all(tmp_path, capsys):
    root = tmp_path / "empty"
    root.mkdir()
    out, f = venture(root, capsys)
    assert f == ["ERROR"] and "not a Ledger venture" in out


def test_bdlc_only_is_1x(tmp_path, capsys):
    root = make_venture(tmp_path, layout_dir=".bdlc", claude=False, canon=False)
    out, f = venture(root, capsys)
    assert f == ["INFO"] and "layout: 1.x" in out


def test_both_ledger_and_bdlc_warns_and_continues(tmp_path, capsys):
    root = make_venture(tmp_path)
    (root / ".bdlc").mkdir()
    (root / ".bdlc/config.md").write_text("# old\n", encoding="utf-8")
    out, f = venture(root, capsys)
    assert "both .ledger/ and .bdlc/" in out
    assert "INFO: layout: 2.0" in out
    assert "ERROR" not in f


def test_ledger_without_layout_is_half_migrated(tmp_path, capsys):
    root = make_venture(tmp_path, cfg=set_key(config_text(), "layout", None))
    out, f = venture(root, capsys)
    assert f == ["WARN"] and "half-migrated" in out


def test_layout_other_value_is_half_migrated(tmp_path, capsys):
    root = make_venture(tmp_path, cfg=set_key(config_text(), "layout", "1.5"))
    out, f = venture(root, capsys)
    assert f == ["WARN"]


def test_empty_config(tmp_path, capsys):
    root = make_venture(tmp_path, cfg="")
    out, f = venture(root, capsys)
    assert f == ["WARN"] and "half-migrated" in out


def test_unreadable_config_reports_not_crashes(tmp_path, capsys):
    root = make_venture(tmp_path)
    (root / ".ledger/config.md").write_bytes(b"- layout: 2.0\n\xff\xfe bad bytes\n")
    out, f = venture(root, capsys)
    assert "ERROR" in f and "unreadable" in out


def test_windows_line_endings(tmp_path, capsys):
    root = make_venture(tmp_path)
    p = root / ".ledger/config.md"
    p.write_bytes(config_text().replace("\n", "\r\n").encode("utf-8"))
    out, f = venture(root, capsys)
    assert "ERROR" not in f and "WARN" not in f, out


# ----------------------------------------------------------------------- config (check 1)

@pytest.mark.parametrize("key", lc.V2_DB_KEYS)
def test_each_v2_db_key_required(tmp_path, capsys, key):
    root = make_venture(tmp_path, cfg=set_key(config_text(), key, None))
    out, f = venture(root, capsys)
    assert f"config key '{key}' missing or unfilled" in out


@pytest.mark.parametrize("key", lc.V2_DB_KEYS)
def test_each_v2_db_key_placeholder(tmp_path, capsys, key):
    root = make_venture(tmp_path, cfg=set_key(config_text(), key, "<database id>"))
    out, f = venture(root, capsys)
    assert f"config key '{key}' missing or unfilled" in out


@pytest.mark.parametrize("key", lc.V2_KEYS)
def test_each_v2_key_required(tmp_path, capsys, key):
    if key == "layout":
        pytest.skip("missing layout is the half-migrated path, tested above")
    root = make_venture(tmp_path, cfg=set_key(config_text(), key, None))
    out, f = venture(root, capsys)
    assert f"config key '{key}' missing or unfilled" in out


@pytest.mark.parametrize("key", ["workspace", "host_account", "surfaces"])
def test_placeholder_value_is_unfilled(tmp_path, capsys, key):
    root = make_venture(tmp_path, cfg=set_key(config_text(), key, "<fill me>"))
    out, _ = venture(root, capsys)
    assert f"config key '{key}' missing or unfilled" in out


def test_partial_placeholder_is_unfilled(tmp_path, capsys):
    # the shipped template line itself: 'convene: weekly, <day>'
    root = make_venture(tmp_path, cfg=set_key(config_text(), "convene", "weekly, <day>"))
    out, _ = venture(root, capsys)
    assert "config key 'convene' missing or unfilled" in out


def test_helper_word_retired(tmp_path, capsys):
    root = make_venture(tmp_path, cfg=set_key(config_text(), "helper_word", RETIRED.capitalize() + "s"))
    out, _ = venture(root, capsys)
    assert "retired word" in out


def test_helper_word_stem_also_refused(tmp_path, capsys):
    root = make_venture(tmp_path, cfg=set_key(config_text(), "helper_word", RETIRED_STEM + "men"))
    out, _ = venture(root, capsys)
    assert "retired word" in out


def test_helper_word_unicode_ok(tmp_path, capsys):
    root = make_venture(tmp_path, cfg=set_key(config_text(), "helper_word", "gu\u00e4rdians"))
    out, f = venture(root, capsys)
    assert "ERROR" not in f, out


@pytest.mark.parametrize("key,val,warn", [
    ("state_store", "notion", False),
    ("state_store", "clickup", True),
    ("recorder", "granola", False),
    ("recorder", "none", False),
    ("recorder", "granola, avoma", False),
    ("recorder", "avoma, granola", True),
    ("recorder", "avoma", True),
    ("crm", "attio", False),
    ("crm", "notion-crm", False),
    ("crm", "salesforce", True),
    ("crm", "other:acme", True),
])
def test_built_options(tmp_path, capsys, key, val, warn):
    root = make_venture(tmp_path, cfg=set_key(config_text(), key, val))
    out, f = venture(root, capsys)
    assert (f"{key}: '" in out and "not built" in out) is warn, out


# ----------------------------------------------------------------------- operators solo/multi

def people_cfg(people_lines, operators):
    text = config_text()
    start = text.index("- Ana: operator")
    end = text.index("- machines:")
    text = text[:start] + "\n".join(people_lines) + "\n" + text[end:]
    return set_key(text, "operators", operators)


@pytest.mark.parametrize("people,ops,err", [
    (["- Ana: operator, mentor, investor, notify: notion"], "solo", False),
    (["- Ana: operator, mentor, investor, notify: notion"], "multi", True),
    (["- Ana: operator, notify: notion", "- Ben: operator, notify: notion, smsalert:15555550100"], "multi", False),
    (["- Ana: operator, notify: notion", "- Ben: operator, notify: notion"], "solo", True),
    (["- Ana: operator", "- Ben: operator, mentor"], "multi", False),  # no notify clause
    (["- Jos\u00e9 \u00c1lvarez: operator, notify: notion", "- \u674e\u96f7: operator, notify: notion"], "multi", False),
    (["- Ana: mentor, notify: notion"], "solo", False),  # zero operators reads as solo
])
def test_operator_count(tmp_path, capsys, people, ops, err):
    root = make_venture(tmp_path, cfg=people_cfg(people, ops))
    out, _ = venture(root, capsys)
    assert ("operator(s); should be" in out) is err, out


def test_operator_count_unknown_value_not_checked(tmp_path, capsys):
    root = make_venture(tmp_path, cfg=people_cfg(["- Ana: operator", "- Ben: operator"], "team"))
    out, _ = venture(root, capsys)
    assert "should be" not in out


def test_no_people_section_does_not_scan_whole_config(tmp_path, capsys):
    # without a People section nothing is counted, so nothing is flagged
    text = people_cfg([], "multi")
    text = re.sub(r"^## People.*$", "## Folks", text, flags=re.M)
    root = make_venture(tmp_path, cfg=text)
    out, _ = venture(root, capsys)
    assert "should be" not in out, out


@pytest.mark.parametrize("snippet", ["## Vaults\n\n- a: b\n", "### Private vault list\n", "- vaults: x\n", "- Vault: y\n"])
def test_config_names_vaults(tmp_path, capsys, snippet):
    root = make_venture(tmp_path, cfg=config_text() + "\n" + snippet)
    out, _ = venture(root, capsys)
    assert "names vaults" in out


def test_config_comment_mentioning_vault_is_fine(tmp_path, capsys):
    # the shipped template mentions vaults inside a comment; that must not trip the check
    assert "vault" in config_text().lower()
    out, f = venture(make_venture(tmp_path), capsys)
    assert "names vaults" not in out


# ----------------------------------------------------------------------- canon (check 2)

@pytest.mark.parametrize("rel", lc.V2_CANON)
def test_missing_canon(tmp_path, capsys, rel):
    root = make_venture(tmp_path)
    (root / rel).unlink()
    out, _ = venture(root, capsys)
    assert f"missing {rel}" in out


# ----------------------------------------------------------------------- CLAUDE block (check 3)

def test_claude_md_missing(tmp_path, capsys):
    out, _ = venture(make_venture(tmp_path, claude=False), capsys)
    assert "no Ledger block" in out


def test_claude_md_without_block(tmp_path, capsys):
    root = make_venture(tmp_path)
    (root / "CLAUDE.md").write_text("# just notes\n", encoding="utf-8")
    out, _ = venture(root, capsys)
    assert "no Ledger block" in out


def test_claude_block_lags(tmp_path, capsys):
    root = make_venture(tmp_path)
    (root / "CLAUDE.md").write_text("<!-- Ledger block v1.9.0. -->\n", encoding="utf-8")
    out, f = venture(root, capsys)
    assert "lags" in out and "v1.9.0 " in out


def test_claude_block_stamp_trailing_punctuation_ignored(tmp_path, capsys):
    tmpl = (REPO / "templates/repo/CLAUDE-ledger-block.md").read_text(encoding="utf-8")
    ver = re.search(r"Ledger block v(\d+(?:\.\d+)*)", tmpl).group(1)
    root = make_venture(tmp_path)
    (root / "CLAUDE.md").write_text(f"<!-- Ledger block v{ver} -->\n", encoding="utf-8")
    out, f = venture(root, capsys)
    assert "lags" not in out, out


# ----------------------------------------------------------------------- vault hygiene (check 23)

def vaults_file(tmp_path, *entries):
    p = tmp_path / "vaults.md"
    p.write_text("# my vaults\n\n" + "\n".join(entries) + "\n", encoding="utf-8")
    return p


VAULT = "- northfield-private | /Users/x/vaults/northfield-private | https://github.com/x/northfield-private | venture northfield | members A, B | created 2026-12-01"


def test_vault_name_leak(tmp_path, capsys):
    root = make_venture(tmp_path)
    (root / "docs/notes.md").write_text("see northfield-private for more\n", encoding="utf-8")
    out, f = venture(root, capsys, vaults_file(tmp_path, VAULT))
    errs = lines(out, "ERROR")
    assert len(errs) == 1 and "docs/notes.md names a vault" in errs[0]
    assert "northfield-private" not in errs[0]  # the name itself is never printed


def test_vault_path_and_url_leak(tmp_path, capsys):
    root = make_venture(tmp_path)
    (root / "a.md").write_text("path /Users/x/vaults/northfield-private/docs\n", encoding="utf-8")
    (root / "b.txt").write_text("url https://github.com/x/northfield-private\n", encoding="utf-8")
    out, _ = venture(root, capsys, vaults_file(tmp_path, VAULT))
    assert "a.md names a vault" in out and "b.txt names a vault" in out


def test_vault_clean_venture(tmp_path, capsys):
    out, f = venture(make_venture(tmp_path), capsys, vaults_file(tmp_path, VAULT))
    assert "ERROR" not in f, out


def test_vault_venture_field_not_treated_as_name(tmp_path, capsys):
    # the 4th field ('venture northfield') is never a search term; nor are fields past the 3rd
    root = make_venture(tmp_path)
    (root / "x.md").write_text("venture northfield, members A, B\n", encoding="utf-8")
    out, f = venture(root, capsys, vaults_file(tmp_path, VAULT))
    assert "ERROR" not in f, out


def test_vault_git_dir_ignored(tmp_path, capsys):
    root = make_venture(tmp_path)
    (root / ".git").mkdir()
    (root / ".git/COMMIT_EDITMSG").write_text("northfield-private\n", encoding="utf-8")
    out, f = venture(root, capsys, vaults_file(tmp_path, VAULT))
    assert "ERROR" not in f, out


def test_vault_binary_file_ignored(tmp_path, capsys):
    root = make_venture(tmp_path)
    (root / "img.bin").write_bytes(b"\xff\xfe\x00ncr-private\x00")
    out, f = venture(root, capsys, vaults_file(tmp_path, VAULT))
    assert "ERROR" not in f, out


def test_vault_short_name_is_whole_token(tmp_path, capsys):
    root = make_venture(tmp_path)  # the template config says 'operators', 'ops' must not match it
    out, f = venture(root, capsys, vaults_file(tmp_path, "- ops | /v/ops | https://github.com/x/ops"))
    assert "ERROR" not in f, out
    (root / "plan.md").write_text("ask the ops vault\n", encoding="utf-8")
    lc.findings.clear()
    out, f = venture(root, capsys, vaults_file(tmp_path, "- ops | /v/ops | https://github.com/x/ops"))
    assert "plan.md names a vault" in out


def test_vault_unicode_name(tmp_path, capsys):
    root = make_venture(tmp_path)
    (root / "u.md").write_text("caf\u00e9-vault notes\n", encoding="utf-8")
    out, _ = venture(root, capsys, vaults_file(tmp_path, "- caf\u00e9-vault | /v/c | https://g/c"))
    assert "u.md names a vault" in out


def test_vaults_file_absent_is_silent(tmp_path, capsys):
    out, f = venture(make_venture(tmp_path), capsys, tmp_path / "nope.md")
    assert "ERROR" not in f


def test_vaults_file_empty_and_non_list_lines(tmp_path, capsys):
    p = tmp_path / "vaults.md"
    p.write_text("", encoding="utf-8")
    out, f = venture(make_venture(tmp_path), capsys, p)
    assert "ERROR" not in f


def test_vaults_file_unreadable_does_not_crash(tmp_path, capsys):
    p = tmp_path / "vaults.md"
    p.write_bytes(b"\xff\xfe- x | y\n")
    out, f = venture(make_venture(tmp_path), capsys, p)
    assert "ERROR" not in f


# ======================================================================= plugin fixture

GOOD_SKILL = """---
name: {name}
description: Does {name}. Use when the user says "run {name}", "{name} now", or "what's {name}?".
---

# {name}

Read `references/ref.md` and `templates/t/one.md`.
"""

ALIAS = """---
name: bdlc-{base}
description: Old name for ledger-{base}. Typed by hand only.
disable-model-invocation: true
---

Do exactly what the `ledger-{base}` skill says.
"""


def make_plugin(tmp_path, version="2.0.0"):
    root = tmp_path / "plugin"
    (root / ".claude-plugin").mkdir(parents=True)
    (root / ".claude-plugin/plugin.json").write_text(json.dumps({"name": "ledger", "version": version}))
    (root / ".claude-plugin/marketplace.json").write_text(json.dumps({"name": "ledger", "plugins": [{"name": "ledger", "source": "./"}]}))
    (root / "CHANGELOG.md").write_text(f"# Changelog\n\n## {version} - 2026-12-15 - x\n\nok\n", encoding="utf-8")
    (root / "references").mkdir()
    (root / "references/ref.md").write_text("See `templates/t/one.md`.\n", encoding="utf-8")
    (root / "templates/t").mkdir(parents=True)
    (root / "templates/t/one.md").write_text("tmpl\n", encoding="utf-8")
    for base in ("alpha", "beta"):
        add_skill(root, f"ledger-{base}", GOOD_SKILL.format(name=f"ledger-{base}"))
        add_skill(root, f"bdlc-{base}", ALIAS.format(base=base))
    return root


def add_skill(root, folder, text):
    d = root / "skills" / folder
    d.mkdir(parents=True, exist_ok=True)
    (d / "SKILL.md").write_text(text, encoding="utf-8")


def plugin(root, capsys):
    return run(lc.check_plugin, root, capsys=capsys)


def test_clean_plugin(tmp_path, capsys):
    out, f = plugin(make_plugin(tmp_path), capsys)
    assert f == ["INFO"], out
    assert "4 skills, 2 user-only aliases, 6 distinct trigger phrases" in out


def test_plugin_wrong_name(tmp_path, capsys):
    root = make_plugin(tmp_path)
    (root / ".claude-plugin/plugin.json").write_text(json.dumps({"name": "bdlc", "version": "2.0.0"}))
    out, _ = plugin(root, capsys)
    assert "plugin.json name is 'bdlc'" in out


def test_plugin_json_missing_reports(tmp_path, capsys):
    root = make_plugin(tmp_path)
    (root / ".claude-plugin/plugin.json").unlink()
    out, f = plugin(root, capsys)
    assert "plugin.json is missing or not valid JSON" in out


def test_plugin_json_invalid_reports(tmp_path, capsys):
    root = make_plugin(tmp_path)
    (root / ".claude-plugin/plugin.json").write_text("{ nope", encoding="utf-8")
    out, _ = plugin(root, capsys)
    assert "plugin.json is missing or not valid JSON" in out


def test_changelog_missing_entry(tmp_path, capsys):
    root = make_plugin(tmp_path, version="2.0.1")
    (root / "CHANGELOG.md").write_text("## 2.0.0 - old\n## 2.0.10 - not this\n## 2.0.1-rc - nor this\n", encoding="utf-8")
    out, _ = plugin(root, capsys)
    assert "CHANGELOG has no entry for 2.0.1" in out


def test_changelog_absent(tmp_path, capsys):
    root = make_plugin(tmp_path)
    (root / "CHANGELOG.md").unlink()
    out, _ = plugin(root, capsys)
    assert "CHANGELOG has no entry" in out


def test_marketplace_without_ledger(tmp_path, capsys):
    root = make_plugin(tmp_path)
    (root / ".claude-plugin/marketplace.json").write_text(json.dumps({"plugins": [{"name": "bdlc"}]}))
    out, _ = plugin(root, capsys)
    assert "marketplace.json lists no 'ledger' plugin" in out


def test_marketplace_missing_reports(tmp_path, capsys):
    root = make_plugin(tmp_path)
    (root / ".claude-plugin/marketplace.json").unlink()
    out, _ = plugin(root, capsys)
    assert "marketplace.json is missing or not valid JSON" in out


def test_frontmatter_name_mismatch(tmp_path, capsys):
    root = make_plugin(tmp_path)
    add_skill(root, "ledger-gamma", GOOD_SKILL.format(name="ledger-gama"))
    out, _ = plugin(root, capsys)
    assert "ledger-gamma: frontmatter name does not match its folder" in out


def test_skill_without_frontmatter_reports_not_crashes(tmp_path, capsys):
    root = make_plugin(tmp_path)
    add_skill(root, "ledger-gamma", "# no frontmatter\n")
    out, _ = plugin(root, capsys)
    assert "ledger-gamma: frontmatter name does not match" in out
    assert "ledger-gamma: frontmatter has no one-line description" in out


def test_skill_without_description(tmp_path, capsys):
    root = make_plugin(tmp_path)
    add_skill(root, "ledger-gamma", "---\nname: ledger-gamma\n---\nbody\n")
    out, _ = plugin(root, capsys)
    assert "ledger-gamma: frontmatter has no one-line description" in out


def test_skill_crlf(tmp_path, capsys):
    root = make_plugin(tmp_path)
    p = root / "skills/ledger-alpha/SKILL.md"
    p.write_bytes(p.read_text(encoding="utf-8").replace("\n", "\r\n").encode())
    out, f = plugin(root, capsys)
    assert f == ["INFO"], out


def test_skill_cites_missing_reference(tmp_path, capsys):
    root = make_plugin(tmp_path)
    add_skill(root, "ledger-gamma", GOOD_SKILL.format(name="ledger-gamma") + "Also `references/gone.md`.\n")
    out, _ = plugin(root, capsys)
    assert "ledger-gamma cites references/gone.md, which does not exist" in out


def test_skill_cites_hidden_template_path(tmp_path, capsys):
    root = make_plugin(tmp_path)
    add_skill(root, "ledger-gamma", GOOD_SKILL.format(name="ledger-gamma") + "From `templates/repo/.ledger/config.md`.\n")
    out, _ = plugin(root, capsys)
    assert "cites templates/repo/.ledger/config.md" in out
    (root / "templates/repo/.ledger").mkdir(parents=True)
    (root / "templates/repo/.ledger/config.md").write_text("x", encoding="utf-8")
    lc.findings.clear()
    out, f = plugin(root, capsys)
    assert "ERROR" not in f, out


def test_reference_cites_missing_template(tmp_path, capsys):
    root = make_plugin(tmp_path)
    (root / "references/ref.md").write_text("See `templates/t/two.md`.\n", encoding="utf-8")
    out, _ = plugin(root, capsys)
    assert "references/ref.md cites templates/t/two.md" in out


def test_template_cites_missing_reference(tmp_path, capsys):
    root = make_plugin(tmp_path)
    (root / "templates/t/one.md").write_text("Per `references/nope.md`.\n", encoding="utf-8")
    out, _ = plugin(root, capsys)
    assert "templates/t/one.md cites references/nope.md" in out


def test_alias_target_missing(tmp_path, capsys):
    root = make_plugin(tmp_path)
    add_skill(root, "bdlc-omega", ALIAS.format(base="omega"))
    out, _ = plugin(root, capsys)
    assert "alias bdlc-omega points at missing ledger-omega" in out


def test_alias_does_not_name_target(tmp_path, capsys):
    root = make_plugin(tmp_path)
    add_skill(root, "bdlc-alpha", "---\nname: bdlc-alpha\ndescription: old.\ndisable-model-invocation: true\n---\nGo elsewhere.\n")
    out, _ = plugin(root, capsys)
    assert "alias bdlc-alpha does not name ledger-alpha" in out


# ----------------------------------------------------------------------- banned terms

@pytest.mark.parametrize("bad,label", [
    (RETIRED, "the retired helper word"),
    (RETIRED.upper() + "S", "the retired helper word"),
    (BARRED, "a term barred from every file"),
    (BARRED_JOINED.title(), "a term barred from every file"),
    ("a" + EM + "b", "em dash"),
])
@pytest.mark.parametrize("where", ["skills/ledger-alpha/notes.md", "references/x.md", "scripts/x.py", "x.json"])
def test_banned_terms_flagged(tmp_path, capsys, bad, label, where):
    root = make_plugin(tmp_path)
    p = root / where
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(f"line one\nthe {bad} here\n", encoding="utf-8")
    out, _ = plugin(root, capsys)
    assert f"{where}:2: {label}" in out, out


def test_retired_word_inside_longer_word_ok(tmp_path, capsys):
    root = make_plugin(tmp_path)
    (root / "references/x.md").write_text(f"a {RETIRED}ful eye; the {RETIRED_STEM}dog\n", encoding="utf-8")
    out, f = plugin(root, capsys)
    assert "ERROR" not in f, out


def test_retired_word_on_never_line_exempt(tmp_path, capsys):
    root = make_plugin(tmp_path)
    (root / "references/x.md").write_text(f'helpers (default). Never "{RETIRED}s".\n', encoding="utf-8")
    out, f = plugin(root, capsys)
    assert "ERROR" not in f, out


def test_never_exemption_does_not_cover_em_dash_or_barred(tmp_path, capsys):
    root = make_plugin(tmp_path)
    (root / "references/x.md").write_text(f"never {EM} never {BARRED}\n", encoding="utf-8")
    out, _ = plugin(root, capsys)
    assert "em dash" in out and "barred" in out


def test_never_exemption_uses_the_real_line_with_unicode_separators(tmp_path, capsys):
    root = make_plugin(tmp_path)
    # U+2028 is a line break for str.splitlines() but not for the line counter
    (root / "references/x.md").write_text(f"x\u2028never\nthe {RETIRED} here\n", encoding="utf-8")
    out, _ = plugin(root, capsys)
    assert "references/x.md:2: the retired helper word" in out, out


@pytest.mark.parametrize("where", ["CHANGELOG.md", "docs/plan.md", "references/x.txt", ".git/x.md", "skills/CHANGELOG.md"])
def test_banned_terms_skipped_paths(tmp_path, capsys, where):
    root = make_plugin(tmp_path)
    p = root / where
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text((p.read_text(encoding="utf-8") if p.exists() else "") + f"{RETIRED} {EM} {BARRED}\n", encoding="utf-8")
    out, f = plugin(root, capsys)
    assert "ERROR" not in f, out


def test_build_report_in_docs_is_scanned(tmp_path, capsys):
    root = make_plugin(tmp_path)
    (root / "docs").mkdir()
    (root / "docs/ledger-2.0-build-report.md").write_text(f"a {EM} b\n", encoding="utf-8")
    out, _ = plugin(root, capsys)
    assert "docs/ledger-2.0-build-report.md:1: em dash" in out


def test_each_occurrence_reported_with_line(tmp_path, capsys):
    root = make_plugin(tmp_path)
    (root / "references/x.md").write_text(f"{EM}\n\n\na{EM}b{EM}\n", encoding="utf-8")
    out, _ = plugin(root, capsys)
    errs = [l for l in lines(out, "ERROR") if "em dash" in l]
    assert errs == ["ERROR: references/x.md:1: em dash"] + ["ERROR: references/x.md:4: em dash"] * 2


# ----------------------------------------------------------------------- trigger phrases

def skill_with(name, desc, user_only=False):
    extra = "disable-model-invocation: true\n" if user_only else ""
    return f"---\nname: {name}\ndescription: {desc}\n{extra}---\nbody\n"


def test_duplicate_phrase_across_skills(tmp_path, capsys):
    root = make_plugin(tmp_path)
    add_skill(root, "ledger-gamma", skill_with("ledger-gamma", 'Use when "Run  LEDGER-alpha".'))
    out, _ = plugin(root, capsys)
    assert "trigger phrase 'run ledger-alpha' claimed by ledger-alpha, ledger-gamma" in out


def test_duplicate_phrase_with_user_only_skill_ok(tmp_path, capsys):
    root = make_plugin(tmp_path)
    add_skill(root, "ledger-gamma", skill_with("ledger-gamma", 'Use when "run ledger-alpha".', user_only=True))
    out, f = plugin(root, capsys)
    assert "ERROR" not in f, out


@pytest.mark.parametrize("phrase", ["what's next?", "set up <name>'s laptop", "ship it! (now)", "@Marge, does this hold", "caf\u00e9 r\u00e9sum\u00e9"])
def test_odd_punctuation_phrases_detected(tmp_path, capsys, phrase):
    root = make_plugin(tmp_path)
    add_skill(root, "ledger-gamma", skill_with("ledger-gamma", f'Use when "{phrase}".'))
    add_skill(root, "ledger-delta", skill_with("ledger-delta", f'Say "{phrase.upper()}" or "x y z".'))
    out, _ = plugin(root, capsys)
    assert f"trigger phrase {phrase.lower()!r} claimed by ledger-delta, ledger-gamma" in out, out


def test_short_phrases_do_not_shift_quote_pairs(tmp_path, capsys):
    root = make_plugin(tmp_path)
    add_skill(root, "ledger-gamma", skill_with("ledger-gamma", 'Use when "a" or "b".'))
    add_skill(root, "ledger-delta", skill_with("ledger-delta", 'Use when "c" or "d".'))
    out, f = plugin(root, capsys)
    assert "ERROR" not in f, out


def test_long_phrase_ignored_without_phantom(tmp_path, capsys):
    root = make_plugin(tmp_path)
    long = "x" * 81
    add_skill(root, "ledger-gamma", skill_with("ledger-gamma", f'Use "{long}" and "{long}2" now.'))
    add_skill(root, "ledger-delta", skill_with("ledger-delta", f'Use "{long}3" and "{long}4" now.'))
    out, f = plugin(root, capsys)
    assert "ERROR" not in f, out


def test_curly_quotes_not_treated_as_phrases(tmp_path, capsys):
    root = make_plugin(tmp_path)
    add_skill(root, "ledger-gamma", skill_with("ledger-gamma", "Use when \u201crun ledger-alpha\u201d."))
    out, f = plugin(root, capsys)
    assert "ERROR" not in f, out  # documented limit: only ASCII double quotes count


# ======================================================================= CLI

def cli(*args):
    return subprocess.run([sys.executable, str(SCRIPT), *args], capture_output=True, text=True)


def test_cli_no_args_prints_help():
    r = cli()
    assert r.returncode == 2 and "usage" in r.stdout.lower()


def test_cli_venture_exit_codes(tmp_path):
    root = make_venture(tmp_path)
    assert cli("--venture", str(root)).returncode == 0
    (root / "docs/canon/org.md").unlink()
    assert cli("--venture", str(root)).returncode == 1


def test_cli_warn_only_exits_zero(tmp_path):
    root = make_venture(tmp_path, cfg="- layout: 1\n")
    r = cli("--venture", str(root))
    assert r.returncode == 0 and r.stdout.startswith("WARN:")


def test_cli_real_plugin_passes():
    r = cli("--plugin", str(REPO))
    assert r.returncode == 0, r.stdout
    assert "ERROR" not in r.stdout


def test_cli_both_modes(tmp_path):
    r = cli("--plugin", str(REPO), "--venture", str(make_venture(tmp_path)))
    assert r.returncode == 0, r.stdout
    assert "INFO: layout: 2.0" in r.stdout


# ======================================================================= cross-file consistency (real repo)

def skill_dirs():
    return sorted(p.parent for p in (REPO / "skills").glob("*/SKILL.md"))


def frontmatter(path):
    text = path.read_text(encoding="utf-8")
    assert text.startswith("---\n"), path
    return text.split("---", 2)[1]


def test_skill_count():
    assert len(skill_dirs()) == 36


@pytest.mark.parametrize("d", skill_dirs(), ids=lambda d: d.name)
def test_name_matches_folder(d):
    m = re.search(r"^name:\s*(\S+)\s*$", frontmatter(d / "SKILL.md"), re.M)
    assert m and m.group(1) == d.name


@pytest.mark.parametrize("d", [d for d in skill_dirs() if d.name.startswith("bdlc-")], ids=lambda d: d.name)
def test_alias_points_at_existing_skill(d):
    target = "ledger-" + d.name[len("bdlc-"):]
    assert (REPO / "skills" / target / "SKILL.md").exists()
    assert f"`{target}`" in (d / "SKILL.md").read_text(encoding="utf-8")
    user_only = re.search(r"^disable-model-invocation:\s*true", frontmatter(d / "SKILL.md"), re.M)
    # CHANGELOG 2.0.0: aliases are user-only except the two 0.12.0 routines call by name
    assert bool(user_only) is (d.name not in ("bdlc-critic", "bdlc-readout"))


def test_every_renamed_skill_has_an_alias():
    for base in RENAMED:
        assert (REPO / f"skills/bdlc-{base}/SKILL.md").exists(), base
    assert sorted(d.name[5:] for d in skill_dirs() if d.name.startswith("bdlc-")) == sorted(RENAMED)


PATH_RX = re.compile(r"(?<![\w/.])((?:references|templates)/[A-Za-z0-9_./{}<>*-]*)")


def cited_paths():
    out = []
    for s in sorted((REPO / "skills").glob("*/SKILL.md")):
        for i, line in enumerate(s.read_text(encoding="utf-8").split("\n"), 1):
            for m in PATH_RX.finditer(line):
                p = m.group(1).rstrip(".,;:)")
                if any(c in p for c in "{}<>*") or p.endswith("/") and p.count("/") == 1:
                    continue
                out.append((f"{s.parent.name}:{i}", p))
    return out


def test_every_cited_path_exists():
    missing = [f"{where} {p}" for where, p in cited_paths() if not (REPO / p).exists()]
    assert not missing, missing


@pytest.mark.parametrize("base", RENAMED)
def test_renamed_skill_checks_layout_first(base):
    text = (REPO / f"skills/ledger-{base}/SKILL.md").read_text(encoding="utf-8")
    assert "Layout first (2.0)" in text
    assert "`references/layout.md`" in text


def plugin_version():
    return json.loads((REPO / ".claude-plugin/plugin.json").read_text())["version"]


def test_claude_block_stamp_not_newer_than_plugin_version():
    # The block's stamp is its own revision and trails the plugin version on a release
    # that leaves the block untouched (2.0.1 did); it may never be newer.
    tmpl = (REPO / "templates/repo/CLAUDE-ledger-block.md").read_text(encoding="utf-8")
    v = lambda x: tuple(int(n) for n in x.split("."))
    stamp = re.search(r"Ledger block v(\d+(?:\.\d+)*)", tmpl).group(1)
    assert v(stamp) <= v(plugin_version())


def test_changelog_top_entry_equals_plugin_version():
    cl = (REPO / "CHANGELOG.md").read_text(encoding="utf-8")
    top = re.search(r"^## (\d+\.\d+\.\d+)\b", cl, re.M).group(1)
    assert top == plugin_version()


def test_marketplace_names_ledger_at_repo_root():
    mp = json.loads((REPO / ".claude-plugin/marketplace.json").read_text())
    assert mp["name"] == "ledger"
    assert [p["source"] for p in mp["plugins"] if p["name"] == "ledger"] == ["./"]


def test_template_config_has_every_v2_key():
    text = (REPO / "templates/repo/.ledger/config.md").read_text(encoding="utf-8")
    for k in lc.V2_KEYS:
        assert lc.config_value(text, k) is not None, k


def test_canon_templates_exist_for_v2_canon():
    for rel in lc.V2_CANON:
        assert (REPO / "templates/canon" / Path(rel).name).exists(), rel


def test_no_em_dash_or_emoji_in_tests_dir():
    emoji = re.compile("[\U0001F300-\U0001FAFF\u2600-\u27bf]")
    for p in (REPO / "tests").rglob("*"):
        if p.is_file() and p.suffix in (".py", ".sh", ".md"):
            t = p.read_text(encoding="utf-8")
            assert EM not in t and not emoji.search(t), p


def test_old_helper_log_key_accepted(tmp_path, capsys):
    # ventures migrated on 2.0.0 or 2.0.1 name the log helper_log_db (2.0.2 renamed it)
    text = config_text().replace("- agent_log_db:", "- helper_log_db:")
    root = make_venture(tmp_path, cfg=text)
    out, f = venture(root, capsys)
    assert "agent_log_db" not in out


def test_agent_log_cites_evidence_2_0_3():
    """2.0.3: the Agent log carries Said by and Source link, contracts carry cite."""
    root = Path(__file__).resolve().parent.parent
    schema = (root / "references" / "notion-schema.md").read_text()
    log = schema.split("### Agent log", 1)[1].split("###", 1)[0]
    for field in ("| Said by |", "| Source link |"):
        assert field in log, field
    action = [l for l in log.splitlines() if l.startswith("| Action |")][0]
    assert " comment," in action
    hl = (root / "references" / "helpers.md").read_text()
    table = hl.split("| Field | Meaning |", 1)[1].split("## Evidence and citations", 1)[0]
    assert "| Said by |" in table and "| Source link |" in table and " comment," in table
    step6 = (root / "skills" / "ledger-helpers" / "SKILL.md").read_text()
    assert "Said by, Source link" in step6
    contracts = (root / "references" / "contracts.md").read_text()
    assert contracts.count("`cite(") >= 2
    helpers = (root / "references" / "helpers.md").read_text()
    assert "## Evidence and citations (2.0.3)" in helpers
    assert "comments are not logged" not in helpers


def test_citation_rules_exact_2_0_4():
    h = (REPO / "references/helpers.md").read_text()
    assert "Closed <date>: answered" in h
    assert "A `hold` row with no `Closed` line is an open question" in h
    assert "file:<path>@<short commit>" in h
    assert "the row that applies a\nreply links the thread" in h or "row that applies a reply links the thread" in h.replace("\n", " ")


def test_convene_prep_kind_and_one_watchdog_row_2_0_5():
    assert "convene-prep" in (REPO / "references/notion-schema.md").read_text()
    assert "convene-prep" in (REPO / "templates/notion/workspace-setup.md").read_text()
    assert "convene-prep" in (REPO / "skills/ledger-migrate/SKILL.md").read_text()
    assert "convene-prep" in (REPO / "skills/ledger-doctor/SKILL.md").read_text()
    assert "never a second row repeating the same comment" in (REPO / "templates/routines/routine-watchdog.md").read_text()


def test_signature_mention_and_cite_copy_2_0_6():
    h = (REPO / "references/helpers.md").read_text()
    assert '<mention url="<register row URL>" />' in h and "Never a\n  bare URL" in h or "Never a bare URL" in h.replace("\n  ", " ")
    assert "copied, never typed" in (REPO / "references/contracts.md").read_text()


def test_the_ledger_leads_2_0_7():
    j = (REPO / "references/journey.md").read_text()
    for step in ("J0", "J1", "J5", "J7", "J9", "J11"):
        assert f"| {step} |" in j
    assert "Later is always a button" in j and "read, never stored" in j
    d = (REPO / "skills/ledger-discovery/SKILL.md").read_text()
    assert "## Context first (2.0.7" in d and "What has changed since" in d
    assert d.index("## Context first") < d.index("## Entry-point routing")
    m = (REPO / "skills/ledger-migrate/SKILL.md").read_text()
    assert "## Step 4b: The 2.0 interview" in m
    for word in ("Who else operates it", "Decision rights", "Scenarios", "Council", "Helpers", "Rhythm"):
        assert word in m
    assert "its Decisions row in Notion in the same step" in m
    i = (REPO / "skills/ledger-intake/SKILL.md").read_text()
    assert "| council |" in i and "| contacts |" in i and "| plan |" in i
    b = (REPO / "templates/repo/CLAUDE-ledger-block.md").read_text()
    assert "Ledger block v2.0.7." in b and "The Ledger leads" in b
    assert "The Ledger leads (2.0.7)" in (REPO / "references/next-step.md").read_text()


def test_doctor_run_fixes_2_0_7():
    s = (REPO / "skills/ledger-setup/SKILL.md").read_text()
    assert "Needs human (checkbox) and Escalation reason (text)" in s
    assert "State `escalated`" in s and "Never silent" in s
    assert "The successor is always discovery (2.0.7)" in s
    doc = (REPO / "skills/ledger-doctor/SKILL.md").read_text()
    assert "an epic in `escalated` (removed in 0.12.0) is RED" in doc
    assert 'starts with \\"Watchdog\\"' in doc or 'starts with "Watchdog"' in doc
    assert "coaching-check-in and observer (2.0.7)" in doc
    assert "counted from the Phase 0 kickoff date" in doc
    assert "no `~/.claude/ledger/registry.md` on this machine at all" in doc


def test_profile_first_question_forms_enablement_2_0_7():
    j = (REPO / "references/journey.md").read_text()
    assert "## The profile comes first (J0b)" in j
    flat = " ".join(j.split())
    assert "Three kinds of question" in flat and "**One choice.**" in flat and "**Quick batch.**" in flat and "**Story.**" in flat
    assert "Never two story questions in one turn" in flat
    e = (REPO / "references/enablement.md").read_text()
    assert "Stand up the Ledger" in e and "one a week" in e
    d = (REPO / "skills/ledger-discovery/SKILL.md").read_text()
    assert "### Stage 3b: The goal tree in Notion" in d and "Several project streams" in d
    m = (REPO / "skills/ledger-migrate/SKILL.md").read_text()
    assert "**Helpers, last**" in m and "The enablement project" in m
    assert "**the profile**" in (REPO / "skills/ledger-setup/SKILL.md").read_text()


def test_first_goals_and_scenarios_2_0_7():
    j = " ".join((REPO / "references/journey.md").read_text().split())
    assert "## First goals and scenarios (J1b)" in j and "| J1b |" in j
    assert "At least one scenario is required to leave onboarding" in j
    assert "Six months from now" in j and "Three years from now" in j
    for f in ("ledger-setup", "ledger-discovery", "ledger-migrate", "ledger-intake"):
        s = " ".join((REPO / f"skills/{f}/SKILL.md").read_text().split())
        assert "Three kinds of question only" in s, f
        assert "Two kinds of question only" not in s, f
    assert "first goals and scenarios" in (REPO / "skills/ledger-setup/SKILL.md").read_text()
    d = (REPO / "skills/ledger-discovery/SKILL.md").read_text()
    assert "- **Scenarios** beside the tree" in d and "First goals and scenarios" in d
    assert "first_scenarios:" in (REPO / "skills/ledger-migrate/SKILL.md").read_text()
    assert "J1b" in (REPO / "skills/ledger-scenarios/SKILL.md").read_text()


def test_journey_round_fixes_2_0_7():
    j = " ".join((REPO / "references/journey.md").read_text().split())
    assert "every batch included, not only the first" in j and "never as a word to type" in j
    assert "**Played back in full before the write.**" in j and "**Never asked again.**" in j
    assert "first_goals:" in (REPO / "references/business-plan-checklist.md").read_text()
