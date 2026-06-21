---
name: session-closeout
description: Close out the current session — summarize work, update handoff note, flag incomplete tasks
triggers:
  - close out
  - closeout
  - end session
  - wrap up
  - session done
  - done for today
  - done for now
  - that's a wrap
  - finish session
  - park it here
---

# Session Closeout

## Instructions for Claude

Perform end-of-session housekeeping: summarize work, update the handoff note, and flag anything incomplete.

### Steps

1. **Find the most recent session note** — Look for today's session note first (`YYYY-MM-DD - *.md` with `#type/session`). If none exists for today, find the most recently modified session note.

2. **Review the session note** — Read its contents to understand what was planned and what was done.

3. **Summarize accomplishments** — If the Summary section is still placeholder text, fill it with a 1-2 sentence overview of what was actually accomplished (based on checked items in Work Done, or ask the user).

4. **Check for incomplete tasks** — Look for unchecked boxes (`- [ ]`) in the Work Done section. Report them:
   ```
   ## Incomplete Tasks Found
   - [ ] Task that wasn't finished
   - [ ] Another unfinished task
   
   Should these carry forward to the next session, or are they no longer needed?
   ```
   
   Wait for user guidance on each.

5. **Update session status** — Change the session note's tag from `#status/active` to `#status/done`.

6. **Update NEXT SESSION PROMPT.md** — Rewrite the handoff note with current state:

   ```markdown
   # Next Session Prompt

   Copy-paste this into your AI assistant (or read it yourself) at the start of your next work session.

   ## What Has Been Completed
   - [Summarize today's accomplishments]
   - [Plus any prior completed work still relevant]

   ## What's Blocked
   - [Anything waiting on external input, approvals, or dependencies]
   - (Nothing — if nothing is blocked)

   ## What To Do Next
   1. [First priority — carry-forward tasks or next logical step]
   2. [Second priority]
   3. [Third priority]

   ## Key Context
   - [Active decisions, constraints, or non-obvious state]
   - [Links to relevant notes]

   ## Success Criteria
   - [How to know the next session was productive]

   ---
   #type/reference #status/active
   ```

7. **Report the closeout** — Confirm:
   - Session note updated and marked done
   - NEXT SESSION PROMPT updated with X priorities
   - N incomplete tasks carried forward (or resolved)
   - Any warnings (stale items, forgotten blockers, etc.)

### Behavior Notes

- If the user hasn't done a session note today, ask if they want to create one first (offer to invoke the new-session skill)
- If NEXT SESSION PROMPT already has content, preserve any "What's Blocked" items that are still relevant — don't blindly overwrite
- If the session note has a "Next Steps" section filled in, use that to inform the "What To Do Next" in the handoff note
- Always ask the user to confirm the NEXT SESSION PROMPT content before writing — this is their handoff to their future self

### Quality Checks

Before finalizing, verify:
- No `{{placeholder}}` text remains in the session note
- The session note has a filled Summary
- All decisions made during the session are linked (check if any decision notes were created today)
- The NEXT SESSION PROMPT priorities are actionable (not vague)
