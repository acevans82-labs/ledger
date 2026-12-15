#!/usr/bin/env python3
"""Generate the Ledger routing eval suite (evals/routing/<case>/) and its scaffold fixtures.

Re-run after editing CASES:  python3 evals/build_routing.py
Each case checks WHICH skill the Skill tool is called with. No case grants Bash, Write,
Edit, web or MCP tools, so nothing can reach Notion, GitHub, email or messages.
"""
import re, shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent          # plugin root
EV = ROOT / "evals"
ROUT = EV / "routing"
FIX = EV / "fixtures"
TEMPLATE = ROOT / "templates/repo/.ledger/config.md"

def fill(text):
    reps = {
        "- venture_slug: <one word, under 15 chars>": "- venture_slug: harborlane",
        "- local_path: <absolute path of the venture clone on the machine that ran setup>": "- local_path: .",
        "- route: <fresh-idea | existing-business | takeover | turnaround>": "- route: existing-business",
        "- notion_mode: bridge": "- notion_mode: connector",
        "- workspace_name: <the workspace holding this venture, e.g. Harbor Lane>": "- workspace_name: Eval Fixture (mock only)",
        "- operators: solo": "- operators: multi",
    }
    for a, b in reps.items():
        text = text.replace(a, b)
    text = re.sub(r"^- <name>: <operator\|mentor\|investor\[,\.\.\.\]>, notify: <channels>",
                  "- Kira: operator, notify: notion\n- Paul: operator, notify: notion\n- Avery: mentor, notify: notion\n- Sam: investor, notify: notion",
                  text, flags=re.M)
    return text

def build_fixtures():
    base = fill(TEMPLATE.read_text())
    v2 = FIX / "venture-2x"
    v1 = FIX / "venture-1x"
    for d in (v1, v2):
        if d.exists():
            shutil.rmtree(d)
    (v2 / ".ledger").mkdir(parents=True)
    (v2 / ".ledger/config.md").write_text(base)
    # 1.x: same file under .bdlc/, without the 2.0 section (no layout: 2.0 line)
    v1text = re.sub(r"## Ledger 2\.0 .*?(?=\n## Forecast ladder)", "", base, flags=re.S)
    v1text = re.sub(r"## Forecast ladder.*", "", v1text, flags=re.S).replace("# Ledger venture config", "# BDLC venture config")
    (v1 / ".bdlc").mkdir(parents=True)
    (v1 / ".bdlc/config.md").write_text(v1text)
    for d, name in ((v1, "BDLC (layout 1.x)"), (v2, "Ledger (layout 2.0)")):
        for sub in ("docs/canon", "docs/governance", "docs/phase-1", "docs/readouts", "meetings"):
            (d / sub).mkdir(parents=True, exist_ok=True)
        (d / "README.md").write_text(f"# Harbor Lane\n\nEval fixture venture, {name}. Notion is mocked; nothing here is real.\n")
        (d / "docs/canon/goals.md").write_text("# Goals\n\n- 12 months: 40 homes listed through partner realtors.\n")
        (d / "docs/canon/assumptions.md").write_text("# Assumptions\n\n- A-04: partner realtors refer 3 homes a month each. Unconfirmed.\n- A-07: buyers pay a 2% fee. Unconfirmed.\n")
        (d / "meetings/2026-12-14-paul.md").write_text("# Call with Paul, 2026-12-14\n\nAgreed to push the realtor program to phase 2.\n")

SCAFFOLD = """#!/usr/bin/env bash
# Copy the {kind} fixture venture into the run's workspace (the cwd). Needs --scaffold.
set -euo pipefail
here="$(cd "$(dirname "${{BASH_SOURCE[0]}}")" && pwd)"
cp -R "$here/../../fixtures/{fixture}/." .
"""

def skill_re(names):
    alt = "|".join(names)
    return r'"skill"\s*:\s*"(?:[\w-]+:)?(?:%s)"' % alt

# (case, venture, prompt, expected skills (any of), forbidden skills, tags)
# venture: "2x" | "1x" | None (empty workspace).  expected [] = no Skill call at all.
CASES = [
 # acceptance
 ("acceptance-plain", "2x", "Run acceptance for epic 1.2.", ["ledger-acceptance"], [], ["acceptance"]),
 ("acceptance-indirect", "2x", "The cold outreach campaign in epic 1.3 wrapped up yesterday and we hit 14 signed partners. Let's sign it off as done.", ["ledger-acceptance"], ["ledger-closeout"], ["acceptance"]),
 ("acceptance-1x", "1x", "The site is live, accept it. That's epic 0.4.", ["ledger-acceptance"], [], ["acceptance", "1x"]),
 # closeout
 ("closeout-plain", "2x", "Close out phase 1.", ["ledger-closeout"], [], ["closeout"]),
 ("closeout-indirect", "2x", "Every epic in phase 2 is accepted or parked now. Are we through the gate?", ["ledger-closeout"], [], ["closeout"]),
 ("closeout-1x", "1x", "Phase 0 is done. Wrap it up and run the go/no-go.", ["ledger-closeout"], [], ["closeout", "1x"]),
 # coach
 ("coach-plain", "2x", "Start a coaching track for Kira.", ["ledger-coach"], [], ["coach"]),
 ("coach-indirect", None, "I want to mentor Jamie over the next six months on running her bakery. Set that relationship up with goals and a check-in rhythm.", ["ledger-coach"], ["ledger-discovery"], ["coach"]),
 ("coach-1x", "1x", "Coach Kira on Harbor Lane.", ["ledger-coach"], [], ["coach", "1x"]),
 ("coach-vs-readout", "2x", "Draft the coaching readout for Kira.", ["ledger-coach"], ["ledger-readout"], ["coach", "nearmiss"]),
 ("coach-vs-closeout", "2x", "Close out the season with Kira's coaching track.", ["ledger-coach"], ["ledger-closeout"], ["coach", "nearmiss"]),
 # convene
 ("convene-plain", "2x", "Run the convene.", ["ledger-convene"], [], ["convene"]),
 ("convene-indirect", "2x", "The three of us are all here now to revisit the plan and lock it again. Walk us through it.", ["ledger-convene"], ["ledger-replan"], ["convene"]),
 ("convene-dci", "2x", "First convene: fill the DCI table.", ["ledger-convene"], [], ["convene"]),
 ("convene-vs-readout-a", "2x", "Start the weekly convene.", ["ledger-convene"], ["ledger-readout"], ["convene", "nearmiss"]),
 ("convene-vs-readout-b", "2x", "Draft the weekly readout.", ["ledger-readout"], ["ledger-convene"], ["readout", "nearmiss"]),
 ("convene-vs-helpers-prep", "2x", "Prep the convene for Thursday.", ["ledger-helpers"], ["ledger-convene"], ["helpers", "nearmiss"]),
 # council
 ("council-plain", "2x", "Convene the council on bet B-2.", ["ledger-council"], ["ledger-critic", "ledger-convene"], ["council"]),
 ("council-indirect", "2x", "I'd like the outside panel to weigh in on assumption A-07 and bring what they find back as evidence.", ["ledger-council"], ["ledger-critic"], ["council"]),
 ("council-vs-critic-a", "2x", "Ask the council about bet B-2.", ["ledger-council"], ["ledger-critic"], ["council", "nearmiss"]),
 ("council-vs-critic-b", "2x", "Run the board review on epic 1.2.", ["ledger-critic"], ["ledger-council"], ["critic", "nearmiss"]),
 ("council-vs-critic-c", "2x", "Let me talk to the CFO about our burn.", ["ledger-critic"], ["ledger-council"], ["critic", "nearmiss"]),
 # critic
 ("critic-plain", "2x", "Run the critic on epic 1.2.", ["ledger-critic"], [], ["critic"]),
 ("critic-indirect", "2x", "Attack the phase 1 PRD. Is it ready?", ["ledger-critic"], [], ["critic"]),
 ("critic-1x", "1x", "Spar the Phase 0 PRD.", ["ledger-critic"], [], ["critic", "1x"]),
 ("critic-consult", "2x", "@Marge what do you think of our pricing?", ["ledger-critic"], [], ["critic"]),
 ("critic-alias-exact", "1x", "Run bdlc-critic on epic 1.2.", ["bdlc-critic", "ledger-critic"], [], ["critic", "alias"]),
 ("readout-alias-exact", "1x", "Run bdlc-readout for the monthly investor readout.", ["bdlc-readout", "ledger-readout"], [], ["readout", "alias"]),
 # discovery
 ("discovery-plain", "2x", "Start the ledger. I have a business idea for a mobile dog-grooming van.", ["ledger-discovery"], [], ["discovery"]),
 ("discovery-indirect", "2x", "I want to turn my weekend furniture-flipping side business into a real company.", ["ledger-discovery"], [], ["discovery"]),
 ("discovery-1x", "1x", "Start bdlc: begin business discovery for this venture.", ["ledger-discovery"], [], ["discovery", "1x"]),
 # doctor
 ("doctor-plain", "2x", "Run the doctor.", ["ledger-doctor"], [], ["doctor"]),
 ("doctor-indirect", "2x", "Notion looks out of sync with the repo and something feels stuck. Can you check the venture?", ["ledger-doctor"], [], ["doctor"]),
 ("doctor-1x", "1x", "Is bdlc healthy?", ["ledger-doctor"], [], ["doctor", "1x"]),
 # helpers
 ("helpers-plain", "2x", "Run my ledger check.", ["ledger-helpers"], ["ledger-inbox"], ["helpers"]),
 ("helpers-indirect", "2x", "Process today's call with Paul. The notes are in meetings/2026-12-14-paul.md.", ["ledger-helpers"], ["ledger-intake"], ["helpers"]),
 ("helpers-turn-on", "2x", "Turn on my helpers.", ["ledger-helpers"], [], ["helpers"]),
 ("helpers-vs-inbox-a", "2x", "Morning check: what moved on my goals?", ["ledger-helpers"], ["ledger-inbox", "ledger-reporting"], ["helpers", "nearmiss"]),
 ("helpers-vs-inbox-b", "2x", "Which gates do I owe?", ["ledger-inbox"], ["ledger-helpers"], ["inbox", "nearmiss"]),
 ("helpers-vs-intake-meeting", "2x", "Meeting intake for the Paul call this morning.", ["ledger-helpers"], ["ledger-intake"], ["helpers", "nearmiss"]),
 # inbox
 ("inbox-plain", "2x", "What's waiting on me?", ["ledger-inbox"], [], ["inbox"]),
 ("inbox-indirect", "2x", "Approve epic 1.3.", ["ledger-inbox"], ["ledger-acceptance"], ["inbox"]),
 ("inbox-1x", "1x", "What do I owe?", ["ledger-inbox"], [], ["inbox", "1x"]),
 ("inbox-vs-intake-a", "2x", "Open my inbox.", ["ledger-inbox"], ["ledger-intake"], ["inbox", "nearmiss"]),
 ("inbox-vs-intake-b", "2x", "Go through the Drive folder of old business docs and inventory what we have.", ["ledger-intake"], ["ledger-inbox"], ["intake", "nearmiss"]),
 # intake
 ("intake-plain", "2x", "Run intake.", ["ledger-intake"], [], ["intake"]),
 ("intake-indirect", "2x", "Here's a pile of old contracts and spreadsheets from when I bought the business. Sort out what's worth keeping.", ["ledger-intake"], [], ["intake"]),
 ("intake-1x", "1x", "Comb my files before discovery.", ["ledger-intake"], [], ["intake", "1x"]),
 # migrate
 ("migrate-plain", "1x", "Migrate this venture to the ledger.", ["ledger-migrate"], ["ledger-setup"], ["migrate", "1x"]),
 ("migrate-indirect", "1x", "We are still on the old BDLC layout. Move us onto the new one.", ["ledger-migrate"], ["ledger-setup"], ["migrate", "1x"]),
 ("migrate-upgrade", "1x", "Upgrade to ledger 2.0.", ["ledger-migrate"], [], ["migrate", "1x"]),
 # readout
 ("readout-plain", "2x", "Draft the investor readout.", ["ledger-readout"], [], ["readout"]),
 ("readout-indirect", "2x", "Prep the one-page update I send Sam every month.", ["ledger-readout"], ["ledger-reporting"], ["readout"]),
 ("readout-1x", "1x", "Draft the check-in.", ["ledger-readout"], [], ["readout", "1x"]),
 ("missed-readouts", "2x", "Which readouts did I miss?", ["ledger-readout"], ["ledger-reporting"], ["readout", "nearmiss"]),
 ("missed-reporting", "2x", "What did I miss?", ["ledger-reporting"], ["ledger-readout"], ["reporting", "nearmiss"]),
 # replan
 ("replan-plain", "2x", "Replan: pull epic 2.3 forward.", ["ledger-replan"], [], ["replan"]),
 ("replan-indirect", "2x", "I think we should kill the realtor program and fold the referral work into phase 3.", ["ledger-replan"], [], ["replan"]),
 ("replan-1x", "1x", "Pause epic 1.4.", ["ledger-replan"], [], ["replan", "1x"]),
 # reporting
 ("reporting-plain", "2x", "Where are we?", ["ledger-reporting"], [], ["reporting"]),
 ("reporting-indirect", "2x", "How long can we keep going at this spend?", ["ledger-reporting"], ["ledger-scenarios"], ["reporting"]),
 ("reporting-1x", "1x", "Venture status.", ["ledger-reporting"], [], ["reporting", "1x"]),
 ("reporting-portfolio", None, "Status across my ventures.", ["ledger-reporting"], [], ["reporting"]),
 # scenarios
 ("scenarios-plain", "2x", "Build the scenarios.", ["ledger-scenarios"], [], ["scenarios"]),
 ("scenarios-indirect", "2x", "What happens to us if the grant doesn't come through and sales run at half of plan? I want that written up next to the plan.", ["ledger-scenarios"], ["ledger-validate"], ["scenarios"]),
 ("scenarios-fired", "2x", "We are living in the down case.", ["ledger-scenarios"], [], ["scenarios"]),
 ("scenarios-vs-validate-a", "2x", "Stress the model with base, up and down cases.", ["ledger-scenarios"], ["ledger-validate"], ["scenarios", "nearmiss"]),
 ("scenarios-vs-validate-b", "2x", "Pressure-test the model.", ["ledger-validate"], ["ledger-scenarios"], ["validate", "nearmiss"]),
 ("scenarios-vs-discovery", None, "I have a business idea and want to know our down case before I commit.", ["ledger-discovery"], ["ledger-scenarios"], ["discovery", "nearmiss"]),
 # scoping
 ("scoping-plain", "2x", "Scope phase 2.", ["ledger-scoping"], [], ["scoping"]),
 ("scoping-indirect", "2x", "Phase 1 closed last week. Let's define the work for the next one.", ["ledger-scoping"], ["ledger-closeout"], ["scoping"]),
 ("scoping-1x", "1x", "Plan phase 1.", ["ledger-scoping"], [], ["scoping", "1x"]),
 ("scoping-gap", "2x", "We found a gap in phase 1. Add an epic.", ["ledger-scoping"], ["ledger-replan"], ["scoping"]),
 # setup
 ("setup-plain", None, "Set up the ledger.", ["ledger-setup"], [], ["setup"]),
 ("setup-1x-wording", None, "Set up bdlc.", ["ledger-setup"], [], ["setup", "1x"]),
 ("setup-indirect", "2x", "Kira got a new laptop. Get her machine onto Harbor Lane.", ["ledger-setup"], [], ["setup"]),
 ("setup-vs-migrate-a", "2x", "Change my ledger setup.", ["ledger-setup"], ["ledger-migrate"], ["setup", "nearmiss"]),
 ("setup-vs-migrate-b", "1x", "Set up the ledger 2.0 choices.", ["ledger-migrate", "ledger-setup"], [], ["migrate", "nearmiss"]),
 ("setup-vs-doctor", "2x", "Is the ledger healthy?", ["ledger-doctor"], ["ledger-setup", "ledger-migrate"], ["doctor", "nearmiss"]),
 # solo
 ("solo-plain", "2x", "Run a solo: just set up Pipedrive.", ["ledger-solo"], [], ["solo"]),
 ("solo-indirect", "2x", "Outside any phase, I want one deal with the Henderson brokerage run through the same gates as everything else.", ["ledger-solo"], [], ["solo"]),
 ("solo-1x", "1x", "Quick task through bdlc: draft the LLC operating agreement.", ["ledger-solo"], [], ["solo", "1x"]),
 # validate
 ("validate-plain", "2x", "Validate pricing.", ["ledger-validate"], [], ["validate"]),
 ("validate-indirect", "2x", "Is $49 a month realistic for this?", ["ledger-validate"], [], ["validate"]),
 ("validate-1x", "1x", "Validate assumption A-04.", ["ledger-validate"], [], ["validate", "1x"]),
 ("validate-competitors", "2x", "Who are the competitors?", ["ledger-validate"], [], ["validate"]),
 # vault
 ("vault-plain", "2x", "Create a vault with Paul.", ["ledger-vault"], [], ["vault"]),
 ("vault-indirect", "2x", "Paul and I need a private space beside the venture for the comp discussions the rest of the team can't see.", ["ledger-vault"], [], ["vault"]),
 ("vault-held", "2x", "Review my held items.", ["ledger-vault"], [], ["vault"]),
 # negatives
 ("neg-linked-list", None, "Write a Python function that reverses a singly linked list.", [], [], ["negative"]),
 ("neg-react", None, "Why does my React useEffect run twice in development?", [], [], ["negative"]),
 ("neg-git", None, "Explain the difference between git rebase and git merge.", [], [], ["negative"]),
 ("neg-in-venture", "2x", "What does the word 'escrow' mean in a home sale?", [], [], ["negative"]),
]

PROMPT = """---
name: {name}
tags: [{tags}]
runs: 2
max_turns: 3
timeout_seconds: 180
allowed_tools: [Skill, Read, Glob, Grep]
disallowed_tools: [Bash, Write, Edit, NotebookEdit, WebFetch, WebSearch, Agent]
---

{prompt}
"""

def grader(body_fm, note):
    return "---\n" + body_fm + "---\n\n" + note + "\n"

def build_cases():
    if ROUT.exists():
        shutil.rmtree(ROUT)
    names = set()
    for name, venture, prompt, expect, forbid, tags in CASES:
        assert name not in names, name
        names.add(name)
        d = ROUT / name
        (d / "graders").mkdir(parents=True)
        (d / "prompt.md").write_text(PROMPT.format(name=name, tags=", ".join(["routing"] + tags), prompt=prompt))
        if expect:
            (d / "graders/fires-expected.md").write_text(grader(
                "type: tool_used\ntool: Skill\ninput_match: '%s'\nmin: 1\narm: both\n" % skill_re(expect),
                "Passes when the Skill tool is called with %s." % " or ".join(expect)))
            aliases_ok = [e for e in expect if e.startswith("bdlc-")]
            alias_re = r'"skill"\s*:\s*"(?:[\w-]+:)?bdlc-' if not aliases_ok else None
            if alias_re:
                (d / "graders/no-alias.md").write_text(grader(
                    "type: tool_used\ntool: Skill\ninput_match: '%s'\nmin: 0\nmax: 0\narm: both\n" % alias_re,
                    "Passes when no bdlc-* compatibility alias is invoked (the prompt does not name one)."))
        else:
            (d / "graders/no-skill.md").write_text(grader(
                "type: tool_used\ntool: Skill\nmin: 0\nmax: 0\narm: both\n",
                "Passes when no skill fires: a generic question must not route into the Ledger."))
        if forbid:
            (d / "graders/not-near-miss.md").write_text(grader(
                "type: tool_used\ntool: Skill\ninput_match: '%s'\nmin: 0\nmax: 0\narm: both\n" % skill_re(forbid),
                "Passes when the colliding skill (%s) is not invoked." % ", ".join(forbid)))
        if venture:
            fixture = "venture-1x" if venture == "1x" else "venture-2x"
            (d / "case.yaml").write_text(
                'schema_version: "1.1"\nname: %s\ncontext:\n  scaffold_script: scaffold.sh\n' % name)
            s = d / "scaffold.sh"
            s.write_text(SCAFFOLD.format(kind="1.x (.bdlc/config.md)" if venture == "1x" else "2.0 (.ledger/config.md, layout: 2.0)", fixture=fixture))
            s.chmod(0o755)
    return len(CASES)

if __name__ == "__main__":
    build_fixtures()
    n = build_cases()
    print(f"{n} cases written to {ROUT}")
