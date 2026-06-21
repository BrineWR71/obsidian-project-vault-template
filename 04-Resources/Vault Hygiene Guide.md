# Vault Hygiene Guide

Keep your vault healthy with regular maintenance. Do this weekly (or automate it).

## Manual Checklist (5 minutes weekly)

- [ ] **Inbox zero** — Process everything in `00-Inbox/`. Move, link, or delete.
- [ ] **Orphan check** — Open Graph View. Any disconnected nodes? Link them or archive.
- [ ] **Status audit** — Search `#status/active`. Is everything still actually active?
- [ ] **NEXT SESSION PROMPT** — Is it current? Update if stale.
- [ ] **Stale blockers** — Search `#status/blocked`. Has anything unblocked?

## Automated Checks (Optional)

If you use scripting (Python, shell, Claude Code), automate these:

| Check | What it catches |
|-------|----------------|
| Broken `[[links]]` | Notes that were renamed or deleted |
| Missing tags | Notes without `#type/` or `#status/` |
| Empty notes | Templates inserted but never filled |
| Stale sessions | Sessions older than 30 days still marked active |
| Orphaned attachments | Files in `Attachments/` with no inbound links |

> **⚠️ Don't use file modification time (mtime) for the stale check.** Syncing
> (Dropbox/iCloud), cloning, or restoring a vault rewrites every file's mtime, so
> right after a sync *nothing* looks stale — or everything does. Read the date from
> the note instead: the `YYYY-MM-DD -` filename prefix or a `Date` field in the note
> body. Those travel with the content; mtime doesn't.

## Ready-to-run: `tools/link_graph.py`

This repo ships a complete, dependency-free version of the link/orphan audit below
(stdlib only — no install). From the vault root:

```bash
python3 tools/link_graph.py .
```

It reports dead `[[wikilinks]]`, ambiguous basenames (two notes sharing a name, which
silently break short links), broken relative md-links, and orphaned notes — and exits
with a `STATUS: OK | NEEDS-ATTENTION` line you can gate a scheduled job on.

## Example: Python Vault Audit Script

```python
import os
import re
from pathlib import Path

VAULT_PATH = Path("./")
LINK_PATTERN = re.compile(r'\[\[([^\]|]+)')

def find_broken_links():
    """Find [[links]] pointing to non-existent notes."""
    all_notes = {p.stem for p in VAULT_PATH.rglob("*.md")}
    broken = []
    for md_file in VAULT_PATH.rglob("*.md"):
        content = md_file.read_text()
        for match in LINK_PATTERN.finditer(content):
            target = match.group(1).split("#")[0].strip()
            if target and target not in all_notes:
                broken.append((md_file.name, target))
    return broken

def find_untagged_notes():
    """Find notes missing #type/ or #status/ tags."""
    untagged = []
    for md_file in VAULT_PATH.rglob("*.md"):
        if md_file.parts[0] in ('.obsidian', 'Templates', 'Attachments'):
            continue
        content = md_file.read_text()
        if '#type/' not in content:
            untagged.append(md_file.name)
    return untagged
```

## Your AI Assistant's Memory Should Index the Vault, Not Copy It

If you use an AI assistant with its own memory store (Claude Code's `~/.claude/`, Cursor rules, etc.), watch for a quiet trap: that store accumulates *content* — learnings, project facts, decisions — that then lives **outside your vault**, invisible to the vault and to any other tool.

**The rule:** the vault is the single source of truth; your AI tool's memory holds only a thin **index that points into the vault** — never a second copy.

- Keep one-line pointers (with links into the vault) in the tool's memory file, so it loads a *map* each session.
- Keep the full notes in the vault, where search, the Graph View, and every other agent can reach them.
- When you catch the tool hoarding content, move it into the vault and leave a pointer behind.

**Why it's worth the discipline:**
- **Tool-independent** — switch assistants and lose nothing; the knowledge is in *your* vault.
- **Can't drift** — exactly one copy, so the index and the truth never disagree.
- **Shared** — anything that reads the vault sees all of it.

The one trade-off: the assistant auto-recalls only the summaries and *searches the vault* for detail. Slightly less instant recall, far more sovereignty.

## When to Archive

Move a note to `05-Archive/` when:
- A project is complete and no longer referenced
- A decision has been superseded (but keep the superseded note for history)
- A session is older than 90 days with no active links to it
- A resource is no longer relevant

Never delete — archive. Searchability is free.

---
#type/reference #status/active
