# CLAUDE.md

This file provides guidance to Claude Code when working with this Obsidian vault.

## Project

This is an Obsidian vault template designed for structured project management. It uses a PARA-inspired folder system (Projects, Areas, Notes, Resources, Archive) with MOCs (Maps of Content) for navigation and wikilinks for interconnection.

## Structure

| Folder | Purpose |
|--------|---------|
| `00-Inbox/` | Quick capture, unsorted items |
| `01-Projects/` | Active projects with deadlines |
| `02-Areas/` | Ongoing responsibilities (no end date) |
| `03-Notes/` | Permanent ideas and knowledge |
| `04-Resources/` | Reference material |
| `05-Archive/` | Done or inactive items |
| `Templates/` | Note templates (do not modify, use as source) |
| `Attachments/` | Images, PDFs, files |
| `Examples/` | Filled template examples (delete when ready) |

## Navigation Files

- `Home.md` — Main navigation hub
- `MOC - Projects.md` — All projects (active, completed, someday)
- `MOC - Sessions.md` — Chronological work log (newest first)
- `MOC - Decisions.md` — Architecture/business decisions by domain
- `NEXT SESSION PROMPT.md` — Handoff note for the next work session
- `START HERE.md` — Onboarding guide for new users

## Templates

All in `Templates/` directory:
- `Template - Session.md` — Work session log
- `Template - Decision.md` — ADR (Architecture Decision Record)
- `Template - Project.md` — Project overview
- `Template - Phase.md` — Project phase breakdown
- `Template - Meeting.md` — Meeting notes
- `Template - Product.md` — Product specification
- `Template - System Module.md` — Technical module documentation

## Tagging Convention

Every note gets two tags at the bottom:

**Type tags:** `#type/session`, `#type/decision`, `#type/project`, `#type/moc`, `#type/reference`, `#type/note`, `#type/phase`, `#type/product`, `#type/meeting`, `#type/area`

**Status tags:** `#status/active`, `#status/done`, `#status/blocked`, `#status/on-hold`, `#status/superseded`, `#status/deprecated`, `#status/someday`

## Linking Rules

- Use `[[wikilinks]]` for all internal connections
- MOCs are the primary navigation layer — every note should be reachable from a MOC
- Sessions link to the project they relate to
- Decisions link to the session where they were made
- NEXT SESSION PROMPT is always the current entry point for work

## Skills

Claude Code skills are available in `.claude/skills/` for common vault operations:

| Skill | Trigger | What it does |
|-------|---------|--------------|
| `vault-health` | "vault health", "vault audit" | Audits for broken links, missing tags, orphaned notes |
| `new-session` | "new session", "start session" | Creates a dated session note, updates MOC |
| `new-decision` | "new decision", "record decision" | Creates an ADR, updates MOC and session |
| `session-closeout` | "close out", "wrap up", "done for today" | Summarizes session, updates handoff note |
| `vault-init` | "init vault", "new project", "setup vault" | Initializes vault for a specific project type |

## Workflow

1. Start a session: create a session note (or use the `new-session` skill)
2. Do work, capturing decisions as they arise
3. End the session: update the session note and NEXT SESSION PROMPT (or use `session-closeout`)
4. Periodically run `vault-health` to keep things tidy

## Rules for Claude

- Never delete user content without explicit confirmation
- When creating notes, always add appropriate `#type/` and `#status/` tags
- Always update the relevant MOC when creating new notes
- Preserve existing content when updating files — append or modify specific sections
- Use the Templates as the source of truth for note format
- Filenames for sessions and decisions start with `YYYY-MM-DD -`
- Sessions in MOC - Sessions are ordered newest first
- When in doubt, ask — don't silently make structural decisions
