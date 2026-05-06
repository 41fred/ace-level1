# Session Logging (All Chats)

Session logs use a **two-tier system**: detailed daily temp logs and brief monthly master logs.

## Tier 1: Temp Logs (Daily, Detailed, Ephemeral)

**Every chat must log work as it happens.** This ensures nothing is lost even if the user walks away without wrapping up.

### How It Works
1. After completing any significant task or milestone, append an entry to a temp log file
2. **Get the GitHub username first:** run `gh api user --jq '.login'` and cache it for the session. This is required — do not skip this step.
3. Use the file path: `logs/temp/{project}-{username}-{YYYY-MM-DD}.md`. The `{username}` segment is mandatory — never omit it.
4. Session-logger will consolidate these into official logs at end of day

### What to Log
- Completed tasks or features
- Decisions made
- Problems solved
- Blockers encountered
- Outstanding items when pausing work

### Temp Log Format
```markdown
## HH:MM - [Brief description]
- What was done
- Key decisions or context
- Any blockers or next steps
```

### Project Mapping

If this workspace has a `## Project Locations` table in CLAUDE.md, use those project names as the `{project}` prefix. If there's only one project (the default for level-1 starter), use `workspace` as the prefix.

Default mapping:
- General workspace work → `workspace-{username}-{date}.md`
- {project1 keywords} → `{project1}-{username}-{date}.md`
- {project2 keywords} → `{project2}-{username}-{date}.md`

(Fill in your projects after `start-here` adds them to CLAUDE.md.)

### When NOT to Log
- Exploratory questions or research that didn't lead anywhere
- Trivial fixes (typos, formatting)
- Conversations without actionable outcomes

## Tier 2: Master Logs (Monthly, Brief, Permanent)

- Consolidated from temp logs by session-logger agent
- Live in `{Project}/logs/{project}-session-log-{YYYY-MM}.md` (or `logs/session-log-{YYYY-MM}.md` if single-project)
- Brief summaries — key accomplishments, outstanding items, action items
- **Never archived** — these are the canonical history
- Only the current month is loaded into context by default

### Archive (Backup Only)

Processed temp logs are moved to `logs/archive/` by session-logger. This archive is excluded from search via `.claudeignore`.

- **Do NOT read archive files** when catching up on project status or figuring out where we left off
- **Use official session logs** and status files for current context
- **Only read archive** if the user explicitly asks to retrace steps from a specific date, or if official logs are missing context
