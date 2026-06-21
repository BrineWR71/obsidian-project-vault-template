---
name: new-session
description: Create a new session note with today's date and link it from MOC - Sessions
triggers:
  - new session
  - start session
  - create session
  - log session
  - begin session
  - session note
---

# New Session

## Instructions for Claude

Create a new session note for today's work and integrate it into the vault.

### Steps

1. **Ask for a title** — Ask the user what this session is about. Keep it short (3-6 words). Example: "Shopify Store Setup", "API Integration Debug", "Marketing Strategy Review"

2. **Determine the date** — Use today's date in YYYY-MM-DD format.

3. **Detect active project** — Look for the most likely active project by:
   - Checking `NEXT SESSION PROMPT.md` for project references
   - Looking at `MOC - Projects.md` for items under "Active"
   - Checking recent session notes for project links
   
   If a project is detectable, pre-fill it in the Links section.

4. **Create the session note** — Create the file at the vault root (or in a Sessions/ subdirectory if one exists) with filename: `YYYY-MM-DD - Title.md`

   Use this content (filled from the Session template):

   ```markdown
   # YYYY-MM-DD — Title

   ## Summary
   [To be filled at session end]

   ## Key Decisions
   - (None yet)

   ## Work Done
   - [ ] 

   ## Issues / Blockers
   - None

   ## Next Steps
   - (To be determined)

   ## Links
   - [[Project Name]] (if detected)
   - [[NEXT SESSION PROMPT]]

   ---
   #type/session #status/active
   ```

5. **Update MOC - Sessions.md** — Add the new session link at the TOP of the Sessions list (below the `## Sessions` heading), formatted as:
   ```
   - [[YYYY-MM-DD - Title]]
   ```

6. **Confirm creation** — Report back:
   - File created: `YYYY-MM-DD - Title.md`
   - Added to MOC - Sessions
   - Linked project (if any)
   - Remind user to update the session note and NEXT SESSION PROMPT at the end of their work

### File Location Logic

- If a `Sessions/` folder exists at the vault root or under `01-Projects/`, place the note there
- Otherwise, place it at the vault root alongside other session notes
- If no session notes exist yet, place it at the vault root

### Edge Cases

- If a session note already exists for today with the same title, append a number: `YYYY-MM-DD - Title 2.md`
- If the user doesn't provide a title, use a generic one like "Work Session" but encourage them to be specific
