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

## Orphan triage: connect, cull, or consolidate

`link_graph.py` *finds* orphans; this is how you *resolve* them. The principle:
**every orphan is either good information → connect it, or it isn't → it's clutter
taking space → cull it.** "Keep it but hide it" (Graph view → Orphans off) is the
one option that fails the test — a graph full of orphans is a *worklist*, not noise
to suppress. So each orphan gets one of three fates:

- **Connect** — real knowledge (notes, plans, learnings) → link it into the graph.
  A Map-of-Content backbone does this cheaply: one hub note per folder, each linking
  its notes and linking up to a root `MAP.md`.
- **Consolidate** — raw data dumps (exported runs, research extracts) → roll a cluster
  under a single hub instead of leaving dozens of floating nodes.
- **Cull** — *not knowledge*. The usual cause: the vault is rooted at a project/code
  directory, so `README`/`CHANGELOG` files (and `node_modules`) become graph nodes.
  Exclude those dirs in `Settings → Files & links → Excluded files`.

Two prevention rules that stop the clutter recurring:
1. **Scope the vault, or exclude code day-one** — don't let a knowledge graph index a
   code repo or a nested sub-vault.
2. **Author lineage at the source** — when you write "from the X session" / "supersedes
   Y", also write the `[[wikilink]]`. Reconstructing relationships later from text is
   lossy; a relationship written as prose is a link that never got made.

### Ready-to-run: `tools/vault_triage.py`

```bash
python3 tools/vault_triage.py .                  # report orphans + cull candidates
python3 tools/vault_triage.py . --apply          # build the MOC backbone (safe, additive)
python3 tools/vault_triage.py . --apply --exclude=node-repo,scratch   # also cull, explicitly
```

Stdlib only. **Culling is never automatic** — the tool only *suggests* code/dep dirs
(a naive "many non-md files" heuristic will flag a knowledge folder full of assets),
and you confirm them with `--exclude`. `--apply` alone only builds the MOC hubs, which
is purely additive. Reload Obsidian after a cull to apply the exclusions.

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

## When to Archive

Move a note to `05-Archive/` when:
- A project is complete and no longer referenced
- A decision has been superseded (but keep the superseded note for history)
- A session is older than 90 days with no active links to it
- A resource is no longer relevant

Never delete — archive. Searchability is free.

---
#type/reference #status/active
