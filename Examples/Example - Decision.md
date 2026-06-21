# PostgreSQL over MongoDB

| Field | Value |
|-------|-------|
| Date | 2026-03-01 |
| Status | Accepted |
| Domain | Technical |

## Context
We need a primary database for the application. Data model has strong relationships (users → orders → items → inventory). Team has experience with both SQL and NoSQL.

## Decision
Use PostgreSQL as the primary database. Relational model fits our data naturally, ACID transactions are critical for payment flows, and the query patterns are well-defined.

## Alternatives Considered
- **MongoDB** — More flexible schema, but our data is inherently relational. Would need manual joins and risk inconsistency in payment flows.
- **MySQL** — Similar relational benefits, but PostgreSQL has better JSON support for our semi-structured metadata fields and better extension ecosystem.

## Consequences
- Strong consistency guarantees for financial data
- Schema migrations required for model changes (use Alembic)
- Team needs to maintain SQL skills (not a concern given current expertise)
- Can still use JSON columns for flexible metadata without a separate document store

## Links
- [[Phase 1 - Foundation]]
- [[System - Database Layer]]
- [[MOC - Decisions]]

---
#type/decision #status/active
