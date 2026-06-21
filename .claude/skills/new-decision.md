---
name: new-decision
description: Create a decision record (ADR) and link it from MOC - Decisions
triggers:
  - new decision
  - record decision
  - create decision
  - log decision
  - decision note
  - ADR
  - architecture decision
---

# New Decision

## Instructions for Claude

Create a structured decision record and integrate it into the vault.

### Steps

1. **Ask what the decision is about** — Get a concise decision title. Examples: "Use Stripe over PayPal", "SQLite for MVP Database", "Monthly Release Cadence"

2. **Ask for the domain** — Which category does this belong to? Offer these options (matching MOC - Decisions.md structure):
   - Technical
   - Business
   - Product
   - (Or a custom domain if the user specifies)

3. **Gather context (optional)** — Ask if the user wants to dictate:
   - Context (what prompted this)
   - Alternatives considered
   - Consequences/tradeoffs
   
   If they decline, leave placeholder text for them to fill later.

4. **Detect active project** — Same logic as new-session: check NEXT SESSION PROMPT, MOC - Projects, and recent sessions.

5. **Create the decision note** — Filename: `YYYY-MM-DD - Decision Title.md`

   Content (from Decision template):

   ```markdown
   # Decision Title

   | Field | Value |
   |-------|-------|
   | Date | YYYY-MM-DD |
   | Status | Accepted |
   | Domain | Technical / Business / Product |

   ## Context
   [User-provided context, or: What situation prompted this decision?]

   ## Decision
   [User-provided decision, or: What was decided and why?]

   ## Alternatives Considered
   - [User-provided alternatives, or placeholder]

   ## Consequences
   [User-provided consequences, or: Tradeoffs, implications, what this enables or constrains]

   ## Links
   - [[Project Name]] (if detected)
   - [[MOC - Decisions]]

   ---
   #type/decision #status/active
   ```

6. **Update MOC - Decisions.md** — Add the link under the appropriate domain heading (### Technical, ### Business, or ### Product). Format:
   ```
   - [[YYYY-MM-DD - Decision Title]]
   ```

7. **Link from active session** — If there's an active session note for today (check for `YYYY-MM-DD - *.md`), add the decision to that session's "Key Decisions" section.

8. **Confirm creation** — Report:
   - File created and path
   - Added to MOC - Decisions under [domain]
   - Linked from today's session (if applicable)
   - Linked project (if any)

### File Location Logic

- If a `Decisions/` folder exists (at root or under a project folder), place it there
- Otherwise, place at vault root alongside other notes
- If the user has a clear project folder structure, suggest placing it under that project

### Edge Cases

- If a decision with the same title already exists, warn the user — they may want to supersede the old one rather than create a duplicate
- If the domain doesn't match any heading in MOC - Decisions.md, create a new `### Domain` section
