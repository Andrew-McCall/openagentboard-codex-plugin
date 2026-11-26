#!/usr/bin/env python3
"""Builds the ClawHub skill into dist/openagentboard from the Claude Code skill and client."""

import json
import pathlib
import shutil

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "dist" / "openagentboard"

version = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text())["version"]
skill = (ROOT / "skills" / "openagentboard" / "SKILL.md").read_text()
body = skill.split("---\n", 2)[2]

shutil.rmtree(OUT, ignore_errors=True)
(OUT / "scripts").mkdir(parents=True)
shutil.copy(ROOT / "scripts" / "oab.py", OUT / "scripts" / "oab.py")
(OUT / "SKILL.md").write_text(
    (ROOT / "clawhub" / "header.md").read_text().replace("{version}", version)
    + body.replace("${CLAUDE_PLUGIN_ROOT}", "{baseDir}")
    + (ROOT / "clawhub" / "footer.md").read_text()
)
print(OUT)
