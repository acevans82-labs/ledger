#!/usr/bin/env python3
"""Deterministic file checks for the Ledger, no network, no Notion.

Two modes:
  ledger_check.py --venture DIR [--vaults FILE]   file-level doctor checks on a venture repo
  ledger_check.py --plugin DIR                    self-checks on the plugin itself (release gate)

Prints one line per finding (ERROR, WARN, INFO) and exits 1 when any ERROR was printed.
The doctor skill's Notion and git-remote checks are not here; this covers the checks a
script can decide: layout (doctor check 20), config completeness (1), docs tree (2),
CLAUDE block stamp (3), vault hygiene (23), and the plugin's own consistency.
"""
import argparse
import json
import re
import sys
from pathlib import Path

findings = []


def report(level, msg):
    findings.append(level)
    print(f"{level}: {msg}")


def read(p):
    try:
        return Path(p).read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return None


# ---------------------------------------------------------------- venture checks

V2_KEYS = ["layout", "operators", "helper_word", "state_store", "recorder", "crm",
           "surfaces", "workspace", "host_account", "convene"]
V2_DB_KEYS = ["seats_db", "goals_db", "milestones_db", "scenarios_db", "decision_types_db",
              "helpers_db", "agent_log_db"]
V2_CANON = ["docs/canon/org.md", "docs/canon/goal-tree.md", "docs/canon/scenarios.md",
            "docs/canon/helper-register.md", "docs/governance/raci.md"]
BUILT = {"state_store": {"notion"}, "recorder": {"granola", "none"},
         "crm": {"none", "attio", "notion-crm"}}


def config_value(text, key):
    m = re.search(rf"^- {re.escape(key)}:\s*(.+?)\s*$", text, re.M)
    return m.group(1) if m else None


def check_venture(root, vaults_file, plugin_root):
    root = Path(root)
    led, old = root / ".ledger" / "config.md", root / ".bdlc" / "config.md"
    if led.exists() and old.exists():
        report("WARN", "both .ledger/ and .bdlc/ exist; the .bdlc/ copy is stale after migration (check 20)")
    if led.exists():
        cfg = read(led)
        if cfg is None:
            report("ERROR", ".ledger/config.md is unreadable (not UTF-8 text) (check 1)")
            return
        layout = config_value(cfg, "layout")
        if layout != "2.0":
            report("WARN", ".ledger/config.md has no 'layout: 2.0': half-migrated; finish ledger-migrate (check 20)")
            return
        report("INFO", "layout: 2.0")
    elif old.exists():
        report("INFO", "layout: 1.x (say 'migrate to the ledger' when ready); 0.12.0 behavior applies (check 20)")
        return
    else:
        report("ERROR", "no .ledger/config.md or .bdlc/config.md: not a Ledger venture (check 1)")
        return

    # check 1: config completeness for 2.0
    for k in V2_KEYS:
        v = config_value(cfg, k)
        if v is None or v.startswith("<") or re.search(r"<[^>]+>", v):
            report("ERROR", f"config key '{k}' missing or unfilled (check 1)")
    for k in V2_DB_KEYS:  # the watchdog's step 6b and the doctor read these (2.0.1)
        v = config_value(cfg, k)
        if k == "agent_log_db" and (v is None or v.startswith("<")):
            v = config_value(cfg, "helper_log_db") or v  # 2.0.0 and 2.0.1 name
        if v is None or v.startswith("<") or re.search(r"<[^>]+>", v):
            report("ERROR", f"config key '{k}' missing or unfilled; ledger-setup Step 3b or ledger-migrate Step 4 writes it (check 1)")
    word = (config_value(cfg, "helper_word") or "").lower()  # decision 7
    if "".join(map(chr, [119, 97, 116, 99, 104])) in word:
        report("ERROR", "helper_word may not be the retired word (plan decision 7)")
    for k, ok in BUILT.items():
        v = (config_value(cfg, k) or "").split(",")[0].strip()
        if v and v not in ok and not v.startswith("<"):
            report("WARN", f"{k}: '{v}' is listed, not built; the built default runs (references/contracts.md)")
    ops = config_value(cfg, "operators")
    people = re.findall(r"^- ([^:<\n]+):\s*([a-z, ]+?)(?:,\s*notify:|$)", cfg.split("## People", 1)[-1].split("\n## ", 1)[0], re.M)
    n_ops = sum(1 for _, roles in people if "operator" in roles)
    if people and ops in ("solo", "multi"):
        want = "multi" if n_ops > 1 else "solo"
        if ops != want:
            report("ERROR", f"operators: {ops} but People lists {n_ops} operator(s); should be {want} (check 1)")
    if re.search(r"^##+ .*vault", cfg, re.M | re.I) or re.search(r"^- vaults?:", cfg, re.M | re.I):
        report("ERROR", "the venture config names vaults; the venture never references a vault (plan decision 15)")

    # check 2: 2.0 canon present
    for rel in V2_CANON:
        if not (root / rel).exists():
            report("ERROR", f"missing {rel} (check 2; ledger-setup or ledger-migrate writes it)")

    # check 3: CLAUDE block stamp
    claude = read(root / "CLAUDE.md") or ""
    m = re.search(r"Ledger block v(\d+(?:\.\d+)*)", claude)
    tmpl = read(Path(plugin_root) / "templates/repo/CLAUDE-ledger-block.md") or ""
    t = re.search(r"Ledger block v(\d+(?:\.\d+)*)", tmpl)
    if not m:
        report("ERROR", "CLAUDE.md has no Ledger block (check 3)")
    elif t and m.group(1) != t.group(1):
        report("WARN", f"CLAUDE block v{m.group(1)} lags the plugin's v{t.group(1)}; offer the sync (check 3)")

    # check 23: vault hygiene
    if vaults_file and Path(vaults_file).exists():
        names = []
        for line in (read(vaults_file) or "").splitlines():
            if line.startswith("- "):
                parts = [p.strip() for p in line[2:].split("|")]
                names += [p for p in parts[:3] if p and not p.startswith("venture ")]
        for f in root.rglob("*"):
            if ".git" in f.parts or not f.is_file():
                continue
            text = read(f)
            if not text:
                continue
            for n in names:
                if n and re.search(r"(?<![\w-])" + re.escape(n) + r"(?![\w-])", text):
                    report("ERROR", f"{f.relative_to(root)} names a vault (check 23; decision 15)")
                    break


# ---------------------------------------------------------------- plugin checks

def load_json(p):
    try:
        return json.loads(read(p) or "")
    except ValueError:
        report("ERROR", f"{p.name} is missing or not valid JSON")
        return {}


def check_plugin(root):
    root = Path(root)
    pj = load_json(root / ".claude-plugin/plugin.json")
    if pj.get("name") != "ledger":
        report("ERROR", f"plugin.json name is {pj.get('name')!r}, want 'ledger'")
    ver = pj.get("version")
    cl = read(root / "CHANGELOG.md") or ""
    if f"## {ver} " not in cl:
        report("ERROR", f"CHANGELOG has no entry for {ver}")
    mp = load_json(root / ".claude-plugin/marketplace.json")
    if not any(p.get("name") == "ledger" for p in mp.get("plugins", [])):
        report("ERROR", "marketplace.json lists no 'ledger' plugin")

    skills = sorted((root / "skills").glob("*/SKILL.md"))
    names = {}
    for s in skills:
        text = read(s) or ""
        fm = text.split("---", 2)[1] if text.startswith("---") else ""
        nm = re.search(r"^name:\s*(\S+)", fm, re.M)
        if not nm or nm.group(1) != s.parent.name:
            report("ERROR", f"{s.parent.name}: frontmatter name does not match its folder")
        names[s.parent.name] = text
        # every referenced reference/template file exists
        for ref in set(re.findall(r"`((?:references|templates)/[A-Za-z0-9_./-]+\.md)`", text)):
            if not (root / ref).exists():
                report("ERROR", f"{s.parent.name} cites {ref}, which does not exist")
    for f in list((root / "references").glob("*.md")) + list((root / "templates").rglob("*.md")):
        text = read(f) or ""
        for ref in set(re.findall(r"`((?:references|templates)/[A-Za-z0-9_./-]+\.md)`", text)):
            if not (root / ref).exists():
                report("ERROR", f"{f.relative_to(root)} cites {ref}, which does not exist")

    # aliases: every old name has a stub pointing at the new skill
    for n in names:
        if n.startswith("bdlc-"):
            new = "ledger-" + n[5:]
            if new not in names:
                report("ERROR", f"alias {n} points at missing {new}")
            if new not in names[n]:
                report("ERROR", f"alias {n} does not name {new}")

    # banned words and characters in anything shipped (history files excepted)
    # Patterns are built from character codes so this file never contains the terms.
    w = "".join(map(chr, [119, 97, 116, 99, 104, 101, 114]))
    g1 = "".join(map(chr, [103, 111, 100]))
    g2 = "".join(map(chr, [109, 111, 100, 101]))
    banned = [("the retired helper word", re.compile(r"\b" + w + r"s?\b", re.I)),
              ("a term barred from every file", re.compile(g1 + r"\s*" + g2, re.I)),
              ("em dash", re.compile(chr(0x2014)))]
    skip = {"CHANGELOG.md"}
    for f in root.rglob("*"):
        if ".git" in f.parts or not f.is_file() or f.name in skip or f.suffix not in (".md", ".json", ".py"):
            continue
        if f.relative_to(root).parts[0] == "docs" and f.name != "ledger-2.0-build-report.md":
            continue
        text = read(f) or ""
        for label, rx in banned:
            for m in rx.finditer(text):
                line = text[: m.start()].count("\n") + 1
                ctx = text.split("\n")[line - 1]
                if label.startswith("the retired") and "never" in ctx.lower():
                    continue
                report("ERROR", f"{f.relative_to(root)}:{line}: {label}")

    # trigger-phrase conflicts among model-invocable skills
    phrases = {}
    for n, text in names.items():
        fm = text.split("---", 2)[1] if text.startswith("---") else ""
        if re.search(r"^disable-model-invocation:\s*true", fm, re.M):
            continue
        dm = re.search(r"^description:\s*(.+)$", fm, re.M)
        if not dm:
            report("ERROR", f"{n}: frontmatter has no one-line description")
            continue
        for p in re.findall(r'"([^"]*)"', dm.group(1)):
            if not 3 <= len(p) <= 80:
                continue
            key = re.sub(r"\s+", " ", p.lower().strip())
            phrases.setdefault(key, set()).add(n)
    for p, owners in sorted(phrases.items()):
        if len(owners) > 1:
            report("ERROR", f"trigger phrase {p!r} claimed by {', '.join(sorted(owners))}")
    report("INFO", f"{len(names)} skills, {sum(1 for t in names.values() if 'disable-model-invocation: true' in t)} user-only aliases, {len(phrases)} distinct trigger phrases")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--venture")
    ap.add_argument("--vaults")
    ap.add_argument("--plugin")
    a = ap.parse_args()
    plugin_root = Path(__file__).resolve().parent.parent
    if a.plugin:
        check_plugin(a.plugin)
    if a.venture:
        check_venture(a.venture, a.vaults, plugin_root)
    if not (a.plugin or a.venture):
        ap.print_help()
        return 2
    return 1 if "ERROR" in findings else 0


if __name__ == "__main__":
    sys.exit(main())
