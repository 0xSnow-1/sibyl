# Requirements: Demo mode with a fake Gmail adapter

## Must be true

- Demo mode processes one golden email end to end through the real pipeline: guards, thread rendering, `decide`, and reply formatting.
- The fake Gmail adapter never sends real email and never imports or calls the Gmail client.
- A demo run writes nothing to Postgres: no events, no tickets, no messages.
- A demo run may read the knowledge base from Postgres.
- The CLI returns the status and the decision, including the reply.
- A golden case is selectable by name, with a default reply case and at least one escalate case available.
- The real poller and `handle_message` path behave exactly as before.
- The golden email set is reused, and the eval dataset and eval results do not change.
- A pytest smoke test proves the demo wiring offline with fakes.

## Technical constraints

- Python 3.13 with uv.
- Add pytest to the dev dependencies.
- The pytest test must not call live models or a real database, and must not require real secrets.
- The fake adapter matches the pipeline's Gmail calls: `address`, `get_message`, `get_thread`, `add_label`, `is_escalated`, and `send_reply`.
- The fake message dicts must match the Gmail shape read by `get_headers`, `get_body`, `has_attachments`, and `guards.skip_reason`.
- The demo must not require the Google OAuth credentials.
- The dashboard is untouched, so dashboard typecheck, lint, and build are not affected.

## Decisions made

- Output surface is a CLI command, `uv run python -m scripts.demo <name>` (easy to run now, reusable by the 1.2 page).
- Scope stays at roadmap 1.1 only, with no `/demo` page, no rate limit, and no cache.
- The demo reads the knowledge base from Postgres and writes nothing, so it matches production behavior.
- The pytest smoke test uses fakes and makes no live model calls.
- Ephemeral writes are avoided with a `persist=False` path in `process`, so there is one decision path and no duplicate logic.
