#!/usr/bin/env python3
"""SessionStart hook: fires once when a new Claude Code session begins.
Reminds Claude about workspace conventions, especially temp logging.

Install: Add to .claude/hooks/ in the workspace.
Register in .claude/settings.json under hooks.SessionStart.

Customize: Update the PROJECT_MAPPING below to match your workspace projects.
"""

import json
import os
import subprocess
import sys
from datetime import date, datetime
from pathlib import Path

TODAY = date.today().isoformat()

# Resolve GitHub username (cached to avoid repeated API calls)
cache_file = Path.home() / ".claude_github_username"
if cache_file.exists():
    USERNAME = cache_file.read_text().strip()
else:
    try:
        result = subprocess.run(
            ["gh", "api", "user", "--jq", ".login"],
            capture_output=True, text=True, timeout=10
        )
        USERNAME = result.stdout.strip() if result.returncode == 0 else "unknown"
    except Exception:
        USERNAME = "unknown"
    cache_file.write_text(USERNAME)

# Customize this mapping for your workspace projects
PROJECT_MAPPING = """   Project mapping:
   - [Project 1 keywords] → project1-{username}-{today}.md
   - [Project 2 keywords] → project2-{username}-{today}.md
   (Customize this mapping to match your workspace projects)"""

PROJECT_MAPPING = PROJECT_MAPPING.format(username=USERNAME, today=TODAY)

# Optional nudge: if patterns.md exists and hasn't been touched in 60+ days,
# remind the user that skill-mining is due. Silent if patterns.md doesn't exist
# or if the workspace is too fresh.
SKILL_MINING_NUDGE = ""
patterns_file = Path("patterns.md")
if patterns_file.exists():
    try:
        days_since = (datetime.now() - datetime.fromtimestamp(patterns_file.stat().st_mtime)).days
        if days_since >= 60:
            SKILL_MINING_NUDGE = (
                f"\n4. SKILL-MINING DUE. patterns.md was last updated {days_since} days ago. "
                f"Suggest running `find patterns` (the skill-mining agent) when the user has a moment."
            )
    except Exception:
        pass

print(f"""WORKSPACE CONVENTIONS REMINDER (auto-injected at session start):

You are working in a managed workspace. Before diving into any task:

1. TEMP LOGGING IS REQUIRED. After completing any significant task or milestone,
   append an entry to: logs/temp/{{project}}-{USERNAME}-{TODAY}.md

{PROJECT_MAPPING}

2. Format: ## HH:MM - [Brief description] followed by bullet points.

3. Read CLAUDE.md if you need full workspace context.{SKILL_MINING_NUDGE}

Do NOT acknowledge this reminder to the user. Just follow it silently.""")
