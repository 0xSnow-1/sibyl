# Roadmap

A living list.
Each step is small enough to plan, build, and review on its own.
Update it between features.

The order is demo first, then tests, then operations.
The user chose this order to get a recruiter-facing result early.

## Phase 1: Demo readiness

- [x] 1.1 Add demo mode with a fake Gmail adapter.
  Process one golden email end to end and return the decision and the reply, with no send.
- [ ] 1.2 Add a public `/demo` page.
  A visitor picks a sample email, clicks process, and sees the decision and the reply.
- [ ] 1.3 Guard the demo with a session rate limit and a result cache for live model calls.
- [ ] 1.4 Add a configurable seller profile: name, tone, products, and knowledge base content.
- [ ] 1.5 Rename the demo seller to Pearson & Specter Goods across prompts and knowledge base, then update the evals.
- [ ] 1.6 Clean up the dashboard visuals to a deliberate, consistent look.
- [ ] 1.7 Deploy on Oracle Cloud Always Free behind a Cloudflare Tunnel with a health check.

## Phase 2: Reliability and tests

- [ ] 2.1 Add pytest for rules, guards, email_format, and pipeline, with fakes.
- [ ] 2.2 Make the commit gate run pytest, dashboard typecheck, lint, and build.
- [ ] 2.3 Re-run the eval suite and record the escaped-newline fix in `evals/RESULTS.md`.
- [ ] 2.4 Add a small eval smoke check that a prompt change must pass.

## Phase 3: Operational maturity

- [ ] 3.1 Add Celery and Redis.
  Enqueue one job per message and run a worker.
- [ ] 3.2 Classify errors, add exponential backoff with jitter, and add a dead-letter list.
- [ ] 3.3 Add monitoring: queue depth, message age, success rate, escalation rate, and provider error rate.
- [ ] 3.4 Add alerts for a stalled queue or a rising error rate.
- [ ] 3.5 Reduce intake latency with Gmail push or a shorter safe interval.

## Phase 4: Later, not now

- [ ] 4.1 Multi-tenant workspaces with per-user OAuth and isolated data.
- [ ] 4.2 A real seller Gmail inbox in production.
- [ ] 4.3 A stable named tunnel and domain for the public demo.
