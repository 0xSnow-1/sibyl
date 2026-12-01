# Mission

## Purpose

Sibyl is a single-tenant autonomous support desk for a small online seller.
It reads each customer email, answers from a curated knowledge base, sends a grounded reply, and escalates risky cases to a person.
It exists so one seller can answer routine mail fast without letting the model promise refunds, shipments, replacements, or dates.

## Audience

- The seller who runs the inbox.
  They need routine mail handled and risky mail surfaced with a proposed next step.
- Recruiters and reviewers who need to try the pipeline from a public link.
  They must not need a terminal, a database, or a paid key.
- The current live profile is the demo seller Pearson & Specter Goods.
  It sells paddle boards and flat-pack shelving.

## Scope

In scope:

- Gmail intake, classification, grounded reply, and deterministic escalation.
- A configurable seller profile per workspace: name, tone, products, and knowledge base content.
- An admin dashboard for events, tickets, messages, and the knowledge base.
- A public demo mode with a seeded sample inbox.
  A visitor processes one email and sees the decision and the reply, with no real send.
- Golden-set evaluations and a pytest suite for core logic.
- A Celery and Redis job queue with better retries and monitoring.
- Free deployment on Oracle Cloud Always Free behind a Cloudflare Tunnel.

Out of scope:

- Full multi-tenant isolation with per-user OAuth.
  The seller profile model must allow it later.
- The personal portfolio website itself.
  This project exposes a demo URL only.
- Real email send inside the public demo.
- Paid managed services such as RDS and ElastiCache.
- Billing.

## Success criteria

- A recruiter opens a URL, picks a sample email, clicks process, and sees a grounded reply or a justified escalation.
  This needs no terminal and no login.
- pytest passes, and the dashboard typecheck, lint, and build pass before a commit is accepted.
- The eval suite runs and records a result, including the escaped-newline fix.
- A failed message is retried with backoff and classified.
  A permanent failure goes to a dead-letter list.
- A prompt or model change is not merged without an eval run.

## Open questions

- A stable public URL needs a named Cloudflare Tunnel and a domain.
  A quick tunnel is temporary and unfit for a resume link.
- The license and reuse terms are undecided.
  The README currently says review only.
- Whether a real seller will connect a production Gmail inbox is deferred.
