---
name: vault-search
description: Full-text search across the whole vault by content using tools/brain.py (FTS5)
triggers:
  - search the vault
  - search my notes
  - find notes about
  - find in vault
  - what do my notes say about
  - vault search
  - grep the vault
---

# Vault Search

## Instructions for Claude

Search the entire vault by *content* (not just filenames) using the local FTS5 index built by `tools/brain.py`.

### Steps

1. **Make sure the index exists / is fresh.** If `tools/brain.db` is missing, or notes have changed a lot since the last build, rebuild it:
   ```
   python tools/brain.py index
   ```
   It's a fast local SQLite FTS5 build — no install, no network. Re-run after adding or heavily editing notes.

2. **Run the search** with the user's terms:
   ```
   python tools/brain.py query "their search terms" --k 8
   ```
   Returns the top matches as a `path` plus a highlighted `snippet` (matched words wrapped in `«…»`).

3. **Read the most relevant hits and answer from them**, citing the note paths so the user can open them in Obsidian. If nothing matches, say so and suggest broader or different terms.

### Notes
- **Stdlib only** (sqlite3's FTS5) — nothing to install.
- Searches note **bodies** (frontmatter is stripped), so it finds content, not just titles.
- `python tools/brain.py stats` shows how many notes are indexed and the DB size.
- Add `--json` for structured output you can post-process.
- Pairs with `vault-health` (structure audit) and `link_graph.py` (link audit): those check the vault's shape, this searches its contents.
