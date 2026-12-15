<!-- Ledger README block. ledger-setup appends this to the venture repo's README.md (creating
the file if absent; append, never overwrite). It exists because the onboarding phrase
lives inside the plugin and a fresh laptop has no plugin: this block is the only
instruction that can be read before Ledger is installed. -->

## Working on this venture from a new machine

This repo runs the Ledger methodology from Claude Code. A new laptop needs the `ledger`
plugin before any Ledger phrase ("onboard my machine", "start business discovery",
"venture status") means anything, and the plugin cannot install itself. Do these four
steps once per machine, in order, then relaunch the Claude desktop app.

**1. Clone the plugin into the local marketplace path.** The path is fixed; every other
machine uses the same one so the plugin's own update check works unchanged.

```bash
mkdir -p ~/.claude/plugins/marketplaces/local-desktop-app-uploads && git clone https://github.com/acevans82-labs/ledger ~/.claude/plugins/marketplaces/local-desktop-app-uploads/ledger
```

The plugin repo is private and lives in the `acevans82-labs` organization (moved there on
2026-09-28 so collaborators can hold read-only access, which a personal private repo
refuses). Every collaborator holds read; only the plugin's owner pushes; if the clone is refused, ask the
mentor to add your GitHub account as a read collaborator on `acevans82-labs/ledger`. A clone
made before the move still works (GitHub redirects the old address); ledger-doctor check 13
repoints it when it notices.

**2. Register the marketplace and enable the plugin.** One command; it merges into the
three files Claude Code reads and creates any that are missing. Nothing already in them
is removed.

```bash
python3 - <<'EOF'
import json, os, datetime
home = os.path.expanduser("~")
mp = f"{home}/.claude/plugins/marketplaces/local-desktop-app-uploads"
plug = f"{mp}/ledger"
now = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="milliseconds").replace("+00:00", "Z")
try:
    ver = json.load(open(f"{plug}/.claude-plugin/plugin.json"))["version"]
except Exception:
    ver = "0.0.0"
def load(p, default):
    try:
        return json.load(open(p))
    except Exception:
        return default
def save(p, d):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    json.dump(d, open(p, "w"), indent=2); open(p, "a").write("\n")
# a: the marketplace manifest
p = f"{mp}/.claude-plugin/marketplace.json"
d = load(p, {"name": "local-desktop-app-uploads", "version": "1.0.0",
             "description": "Locally uploaded plugins via Claude Desktop app",
             "owner": {"name": "Local User"}, "plugins": []})
if not any(x.get("name") == "ledger" for x in d.setdefault("plugins", [])):
    d["plugins"].append({"name": "ledger", "version": ver, "source": "./ledger"})
save(p, d)
# b: the known marketplaces list
p = f"{home}/.claude/plugins/known_marketplaces.json"
d = load(p, {})
d.setdefault("local-desktop-app-uploads", {"source": {"source": "directory", "path": mp},
                                            "installLocation": mp, "lastUpdated": now})
save(p, d)
# c: the installed plugins list
p = f"{home}/.claude/plugins/installed_plugins.json"
d = load(p, {"version": 2, "plugins": {}})
d.setdefault("plugins", {}).setdefault("ledger@local-desktop-app-uploads", [
    {"scope": "user", "installPath": plug, "version": ver, "installedAt": now, "lastUpdated": now}])
save(p, d)
# d: enable it
p = f"{home}/.claude/settings.json"
d = load(p, {})
d.setdefault("enabledPlugins", {})["ledger@local-desktop-app-uploads"] = True
save(p, d)
print("ledger", ver, "registered and enabled; relaunch the Claude desktop app")
EOF
```

**3. Fully quit and relaunch the Claude desktop app.** Plugins load at launch; a new
session in the old app will not see the skills.

**4. Open a session in a fresh clone of THIS repo and say the onboarding phrase.** Clone
to `~/Ventures/<slug>`, not under `~/Documents` or `~/Desktop`: on a Mac with iCloud
Desktop and Documents sync those folders rewrite files behind git's back and produce
` 2.md` duplicates and "conflicted copy" files.

```bash
mkdir -p ~/Ventures && git clone {{repo_url}} ~/Ventures/{{slug}}
```

Then, in a Claude Code session rooted at that folder:

> onboard my machine for {{display_name}}

The onboarding run reads `.ledger/config.md`, asks who you are from the people listed there,
checks Notion on your account, adds this machine to the registry, and tells you the first
phrase for your role.

**Every session after that:** pull before you start, push after every commit. Nothing in
this repo is real to anyone else until it is on origin (the plugin's
`references/sync-discipline.md`; the doctor checks it).
