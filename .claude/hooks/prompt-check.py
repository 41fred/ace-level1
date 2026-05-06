#!/usr/bin/env python3
"""UserPromptSubmit hook: fires on every user message.
Lightweight reminder to keep temp logging top of mind.

Checks if any temp log exists for today. If not, the reminder is stronger.
If one exists, gives a shorter nudge.
"""

import os
import subprocess
import sys
from datetime import date
from pathlib import Path

TODAY = date.today().isoformat()
# CLAUDE_PROJECT_DIR is set by Claude Code when running hooks. Fall back to
# resolving from this script's location (../../ from .claude/hooks/).
WORKSPACE_ROOT = Path(os.environ.get("CLAUDE_PROJECT_DIR") or Path(__file__).resolve().parent.parent.parent)
TEMP_LOG_DIR = WORKSPACE_ROOT / "logs/temp"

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

if TEMP_LOG_DIR.is_dir():
    today_logs = list(TEMP_LOG_DIR.glob(f"*-{TODAY}.md"))
    if not today_logs:
        print(f"TEMP LOG REMINDER: No temp logs exist for today ({TODAY}).")
        print("If you've done significant work this session, create a temp log entry now.")
        print(f"File: logs/temp/{{project}}-{USERNAME}-{TODAY}.md")
    else:
        print("TEMP LOG: Remember to update logs/temp/ if you complete significant work.")
