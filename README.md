# Obsidian Project Vault Template

A structured Obsidian vault template designed for **project-based work** — software builds, businesses, creative projects, research initiatives. Optimized for AI-assisted workflows (Claude Code, GPT, Copilot) but works perfectly without them.

Built from real production use managing an automated e-commerce business through 8 build phases, 600+ tests, and 100+ vault notes. Refined with patterns from the top-rated open source Obsidian templates.

## Philosophy

1. **Capture first, organize later** — The Inbox exists so you never lose a thought while deciding where it goes
2. **MOCs over deep folders** — Max 2 levels of nesting. Navigation happens through linked Maps of Content, not folder drilling
3. **Templates make consistency free** — Every note type has a template. Creating a new decision record takes 10 seconds
4. **Status tags drive workflow** — `#status/active`, `#status/blocked`, `#status/done` let you filter across the entire vault
5. **Sessions create accountability** — Dated work logs with checkboxes make progress visible and handoffs seamless
6. **Zero required plugins** — Works with core Obsidian. Community plugins enhance but aren't required

## Quick Start

1. Click **"Use this template"** on GitHub (or clone/download)
2. Open the folder as a vault in Obsidian
3. Read `START HERE.md` inside the vault
4. Delete the `Examples/` folder once you understand the patterns
5. Start capturing in `00-Inbox/`

## Folder Structure

```
├── 00-Inbox/          Capture anything here first
├── 01-Projects/       Active work with deadlines and phases
├── 02-Areas/          Ongoing domains (marketing, finance, ops)
├── 03-Notes/          Permanent knowledge and ideas
├── 04-Resources/      Reference material, guides, specs
├── 05-Archive/        Completed or inactive (out of sight, still searchable)
├── Templates/         Note templates (Session, Decision, Project, etc.)
├── Attachments/       Images, PDFs, media files
├── Examples/          Filled-in examples of every template (delete when ready)
└── Home.md            Your main navigation hub
```

**Why numbered prefixes?** Sort stability. Folders always appear in this order regardless of OS or file manager. The numbers don't imply priority — they group by function.

## What's Included

### Templates (7)
| Template | Use Case |
|----------|----------|
| Session | Daily/weekly work log with decisions, tasks, blockers, next steps |
| Decision | Architecture Decision Record (ADR) — context, choice, tradeoffs |
| Project | Project overview with phases, status, links |
| Phase | Build milestone with inputs, outputs, acceptance criteria |
| System Module | Technical component documentation |
| Product/Deliverable | Trackable output with status and metrics |
| Meeting | Agenda, attendees, decisions, action items |

### Navigation
| File | Purpose |
|------|---------|
| `Home.md` | Main hub — links to all MOCs and active work |
| `MOC - Projects.md` | Index of all projects |
| `MOC - Decisions.md` | Index of all ADRs |
| `MOC - Sessions.md` | Chronological work log |
| `NEXT SESSION PROMPT.md` | Handoff context for your next work session |

### Conventions
- **Tags:** `#type/X` + `#status/Y` at the bottom of every note
- **Dates:** `YYYY-MM-DD` everywhere (file names, frontmatter, content)
- **Links:** Every note ends with a `## Links` section for backlinks
- **Tables:** Structured metadata in markdown tables (not YAML frontmatter)

## Tagging System

### Type Tags
| Tag | When to use |
|-----|-------------|
| `#type/session` | Work log entries |
| `#type/decision` | Architecture/business decisions |
| `#type/project` | Project overview notes |
| `#type/phase` | Build milestones |
| `#type/system` | Technical component docs |
| `#type/product` | Deliverables and outputs |
| `#type/meeting` | Meeting notes |
| `#type/moc` | Maps of Content |
| `#type/reference` | Reference material |
| `#type/note` | Standalone ideas/knowledge |

### Status Tags
| Tag | Meaning |
|-----|---------|
| `#status/active` | Currently in use or in progress |
| `#status/blocked` | Waiting on something external |
| `#status/draft` | Started but not complete |
| `#status/done` | Completed |
| `#status/archived` | Moved to Archive, kept for history |
| `#status/someday` | Captured for later, not committed |

## AI-Assisted Workflow (Optional)

This template is designed to work well with AI coding assistants:

- **`NEXT SESSION PROMPT.md`** — Copy-paste into your AI assistant at the start of each session. Contains full context of what's done, what's blocked, and what to do next.
- **Session logs** — Give your AI context about prior work without re-explaining
- **Decision records** — AI can reference past decisions to maintain consistency
- **Vault hygiene** — Automated scripts can audit for broken links, orphaned notes, stale references (see `04-Resources/Vault Hygiene Guide.md`)

## Customization

### For Software Projects
- Add `Systems/` under `01-Projects/YourProject/` for architecture docs
- Use Phase templates for sprint/milestone tracking
- Decision records become ADRs linked to code commits

### For Businesses
- Add `Accounts/`, `Financial/`, `Marketing/` under `02-Areas/`
- Use Product templates for inventory/catalog tracking
- Decision records capture business strategy choices

### For Research
- Add `Literature/`, `Experiments/` under `01-Projects/`
- Use Note templates for literature reviews
- Decision records become methodology choices

## Recommended Plugins (Optional)

These community plugins enhance the template but aren't required:

| Plugin | What it adds |
|--------|-------------|
| Templater | Auto-fill dates, dynamic template fields |
| Dataview | Query notes by tags/status (live dashboards) |
| Calendar | Visual daily note navigation |
| Periodic Notes | Auto-create daily/weekly/monthly notes |
| Natural Language Dates | Type "next Tuesday" → `2026-06-23` |

## License

MIT — use it however you want. Attribution appreciated but not required.

## Contributing

Found a pattern that works well? Open a PR. The goal is a template that helps people ship projects, not a museum of organizational theory.
