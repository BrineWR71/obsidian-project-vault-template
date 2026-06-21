# SaaS MVP — TaskFlow

| Field | Value |
|-------|-------|
| Status | Active |
| Started | 2026-02-15 |
| Target | 2026-05-01 (beta launch) |
| Owner | Team |

## Goal
Launch a project management SaaS that helps small teams track work with less overhead than Jira but more structure than a spreadsheet. Target: 50 beta users by end of month 1.

## Phases
| Phase | Status | Notes |
|-------|--------|-------|
| Phase 1 — Foundation | Complete | Auth, DB, API skeleton (38 tests) |
| Phase 2 — Payment | In Progress | Stripe integration, subscription tiers |
| Phase 3 — Core Features | Not started | Tasks, boards, team invites |
| Phase 4 — Beta Launch | Not started | Landing page, onboarding, analytics |

## Key Decisions
- [[20260301 - PostgreSQL over MongoDB]]
- [[20260315 - JWT over session tokens]]
- [[20260315 - Stripe over Square]]

## Current Status
Phase 2 in progress. Stripe test mode working, blocked on business verification (ETA: March 17). Using the time to write webhook handlers and add rate limiting.

## Links
- [[MOC - Projects]]
- [[MOC - Sessions]]

---
#type/project #status/active
