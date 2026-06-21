---
name: vault-init
description: Initialize the vault for a new project — create project note, folders, first session, and update Home
triggers:
  - init vault
  - initialize vault
  - set up vault
  - setup vault
  - start new project
  - create project
  - new project
  - bootstrap vault
---

# Vault Initialization

## Instructions for Claude

Guide the user through setting up this vault template for their specific project. Creates the project structure, first notes, and configures navigation.

### Steps

1. **Ask project type** — Present options:
   - **Software** — coding project (adds: Architecture, APIs, Deployment areas)
   - **Business** — business venture (adds: Finance, Marketing, Operations areas)
   - **Research** — academic or exploratory (adds: Literature, Methods, Findings areas)
   - **Freelance** — client work (adds: Clients, Deliverables, Invoicing areas)
   - **Custom** — ask user what domains they need

2. **Gather project info:**
   - Project name (required)
   - One-sentence goal (required)
   - Owner name (required)
   - Target date or "ongoing" (optional, default: ongoing)

3. **Create domain folders** — Under `02-Areas/`, create subdirectories based on project type:

   **Software:**
   - `02-Areas/Architecture/`
   - `02-Areas/APIs/`
   - `02-Areas/Deployment/`
   - `02-Areas/Testing/`

   **Business:**
   - `02-Areas/Finance/`
   - `02-Areas/Marketing/`
   - `02-Areas/Operations/`
   - `02-Areas/Legal/`

   **Research:**
   - `02-Areas/Literature/`
   - `02-Areas/Methods/`
   - `02-Areas/Findings/`
   - `02-Areas/Data/`

   **Freelance:**
   - `02-Areas/Clients/`
   - `02-Areas/Deliverables/`
   - `02-Areas/Invoicing/`
   - `02-Areas/Proposals/`

   Place a `.gitkeep` in each so empty folders are preserved.

4. **Create the project note** — File: `01-Projects/Project Name.md`

   ```markdown
   # Project Name

   | Field | Value |
   |-------|-------|
   | Status | Active |
   | Started | YYYY-MM-DD |
   | Target | target or ongoing |
   | Owner | owner name |

   ## Goal
   One-sentence goal from user

   ## Phases
   | Phase | Status | Notes |
   |-------|--------|-------|
   | Phase 1 — Setup | Active | Initial project setup |

   ## Key Decisions
   - (None yet — record decisions as you go)

   ## Current Status
   Project initialized. Ready to begin work.

   ## Links
   - [[MOC - Projects]]
   - [[MOC - Sessions]]
   - [[Home]]

   ---
   #type/project #status/active
   ```

5. **Create the first session note** — Use today's date: `YYYY-MM-DD - Project Setup.md`

   ```markdown
   # YYYY-MM-DD — Project Setup

   ## Summary
   Initialized vault structure for [Project Name]. Created project note, domain folders, and navigation links.

   ## Key Decisions
   - Project type: [type] — determines area structure

   ## Work Done
   - [x] Vault initialized with [type] template
   - [x] Project note created
   - [x] Domain folders created under 02-Areas/
   - [x] Navigation updated (Home, MOCs)

   ## Issues / Blockers
   - None

   ## Next Steps
   - Define Phase 1 scope and tasks
   - Begin actual project work

   ## Links
   - [[Project Name]]
   - [[NEXT SESSION PROMPT]]

   ---
   #type/session #status/done
   ```

6. **Update MOC - Projects.md** — Add under "## Active":
   ```
   - [[Project Name]]
   ```

7. **Update MOC - Sessions.md** — Add at top of Sessions list:
   ```
   - [[YYYY-MM-DD - Project Setup]]
   ```

8. **Update Home.md** — In the "## Active Work" section, add:
   ```
   - [[Project Name]] — one-sentence goal
   ```

9. **Update NEXT SESSION PROMPT.md** — Fill it with actionable first-session content:

   ```markdown
   # Next Session Prompt

   ## What Has Been Completed
   - Vault initialized for [Project Name] ([type] template)
   - Project note, domain folders, and navigation created

   ## What's Blocked
   - Nothing

   ## What To Do Next
   1. Define Phase 1 scope — what are the first deliverables?
   2. Break Phase 1 into concrete tasks
   3. Begin work on the first task

   ## Key Context
   - Project type: [type]
   - Goal: [goal]
   - Domain areas set up: [list areas]

   ## Success Criteria
   - Phase 1 scope defined with clear tasks
   - First meaningful work artifact created

   ---
   #type/reference #status/active
   ```

10. **Create domain-specific MOCs (if applicable)** — For business and software types, create additional MOCs:

    **Software:** `MOC - Architecture.md` with sections for System Design, Data Model, Integrations
    **Business:** `MOC - Finance.md` with sections for Revenue, Costs, P&L

    Only create these if the project type clearly warrants them. Keep them minimal — they'll grow organically.

11. **Confirm initialization** — Report:
    - Project created: [name] ([type])
    - Folders created: [list]
    - Notes created: project note, first session
    - MOCs updated: Projects, Sessions
    - Home updated
    - NEXT SESSION PROMPT ready
    - Suggest: "You're ready to start. Run `new session` when you begin your next work block."

### Edge Cases

- If a project already exists in `01-Projects/`, warn before overwriting
- If `02-Areas/` already has subdirectories, don't delete them — only add new ones
- If Home.md already has project links under Active Work, append rather than replace
- If the user wants multiple projects, run this skill once per project
