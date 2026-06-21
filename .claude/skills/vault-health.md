---
name: vault-health
description: Audit vault for broken links, missing tags, orphaned notes, and stale content
triggers:
  - vault health
  - vault check
  - check the vault
  - vault audit
  - vault hygiene
  - audit my vault
  - check for broken links
---

# Vault Health Audit

## Instructions for Claude

Run a comprehensive health audit of the Obsidian vault. Check each category below, report findings, and offer to fix safe issues.

### 1. Broken Links

Scan all `.md` files for `[[wikilinks]]`. For each link target, verify a matching `.md` file exists somewhere in the vault. Report all broken links grouped by source file.

**How to check:**
```bash
# Extract all wikilinks from all markdown files
grep -roh '\[\[[^]]*\]\]' . --include="*.md" | sort -u
# For each link, search for a matching file (case-insensitive, with or without path)
```

Ignore links to:
- Headings within the same file (`[[#heading]]`)
- External URLs
- Aliases (the part after `|` in `[[target|alias]]`)

### 2. Missing Tags

Every content note should have both a `#type/` tag and a `#status/` tag (typically at the bottom). Scan all `.md` files outside of `Templates/` and `Examples/` directories.

Valid type tags: `#type/session`, `#type/decision`, `#type/project`, `#type/moc`, `#type/reference`, `#type/note`, `#type/phase`, `#type/product`, `#type/meeting`, `#type/area`

Valid status tags: `#status/active`, `#status/done`, `#status/blocked`, `#status/on-hold`, `#status/superseded`, `#status/deprecated`, `#status/someday`

Report notes missing either tag category.

### 3. Empty Notes

Find notes that contain only template placeholders (still have `{{` markers) or have fewer than 50 characters of actual content (excluding frontmatter and tags). Exclude the Templates/ directory itself.

### 4. Orphaned Notes

A note is orphaned if NO other note links to it via `[[wikilink]]`. Check all notes outside of:
- `00-Inbox/` (inbox items are expected to be unlinked temporarily)
- `Templates/`
- `Examples/`
- `Home.md`, `START HERE.md`, `NEXT SESSION PROMPT.md` (these are entry points)

### 5. Stale Status

Find notes tagged `#status/active` where the file's modification date is older than 30 days. These may need status updates.

### 6. Missing MOC Entries

Check that:
- All `#type/project` notes are linked from `MOC - Projects.md`
- All `#type/session` notes are linked from `MOC - Sessions.md`
- All `#type/decision` notes are linked from `MOC - Decisions.md`

### Output Format

Present findings as a structured report:

```
## Vault Health Report — YYYY-MM-DD

### Summary
- X broken links
- X notes missing tags
- X empty notes
- X orphaned notes
- X stale active notes
- X missing MOC entries

### Broken Links
| Source File | Broken Link |
|-------------|-------------|
| ... | ... |

### Missing Tags
[list files and what's missing]

### Empty Notes
[list files]

### Orphaned Notes
[list files]

### Stale Notes (>30 days, still active)
[list files with last modified date]

### Missing MOC Entries
[list files and which MOC they should be in]
```

### Auto-Fix Offers

After presenting the report, offer to fix these safe issues (ask before proceeding):

1. **Add missing tags** — append `#type/note #status/active` to notes missing tags (conservative defaults)
2. **Create stub notes** for broken link targets — create minimal note with title and `#type/note #status/active`
3. **Add MOC entries** — append links to the appropriate MOC file
4. **Update stale status** — change `#status/active` to `#status/on-hold` for notes older than 30 days (ask which ones)

Never auto-fix without explicit user confirmation. Present the proposed changes and wait for approval.
