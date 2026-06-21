# Next Session Prompt (Example)

## What Has Been Completed
- Phase 1 (Foundation) complete: Auth, DB, API skeleton, 38 tests passing
- Phase 2 (Payment) partially complete: Stripe test mode working, JWT auth done
- 3 sessions of work logged (Feb 15, Mar 1, Mar 15)
- 5 architecture decisions documented

## What's Blocked
- Stripe business verification (submitted Mar 14, ETA Mar 17)
- SSL certificate for webhook endpoint (need to configure on hosting provider)

## What To Do Next
1. **Webhook handlers** — Implement Stripe webhook processing (payment_intent.succeeded, charge.failed, subscription.updated)
2. **Rate limiting** — Add rate limiting to auth routes (prevent brute force)
3. **Subscription tiers** — Define Free/Pro/Team tiers in Stripe dashboard once verified
4. **Phase 2 completion** — Write remaining tests, update phase status

## Key Context
- All payment flows MUST go through Stripe (never handle card data directly)
- JWT tokens expire in 15 minutes, refresh tokens in 7 days (decision in [[20260315 - JWT over session tokens]])
- Test mode uses `sk_test_` keys; production keys will be different after verification

## Success Criteria
- All webhook handlers implemented with idempotency keys
- Rate limiting active (100 req/min per IP on auth routes)
- Phase 2 fully complete except production keys (blocked on verification)
- Test count above 50
