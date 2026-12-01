# Plan: Demo mode with a fake Gmail adapter

Roadmap item: 1.1 Add demo mode with a fake Gmail adapter.
Process one golden email end to end and return the decision and the reply, with no send.

## Goal

Add a demo path that runs one golden email through the real pipeline using a fake Gmail adapter.
It returns the decision and the reply, sends no real email, and writes nothing to Postgres.

## Out of scope

- The public `/demo` page (roadmap 1.2).
- Session rate limit and result cache (roadmap 1.3).
- Configurable seller profile (roadmap 1.4).
- Dashboard changes of any kind.
- Changes to the eval dataset, eval results, or eval run artifacts.

## Approach

Add a fake Gmail adapter that matches the methods the pipeline calls, and build Gmail-shaped message and thread dicts from an existing golden email.
Add a `persist` flag to `app.pipeline.process` so the demo skips all database writes while it still reads the knowledge base from Postgres and calls the live models.
Add a small CLI at `scripts/demo.py` that wires the fake adapter into `process(..., persist=False)` and prints the decision and the reply as JSON.
Add pytest with an offline smoke test that uses fakes for Gmail, the database, and `decide`.

A fresh implementer must be able to follow the rules below from this file alone.

## Task groups

Work one group at a time.
Stop after each **risky** group until the user approves it.
Tick each task `- [x]` only when that task is done and committed.
Leave unfinished tasks as `- [ ]`.
Use this list as your progress scratch pad. Do not clear it.

1. Fake Gmail adapter and golden fixture builder
   - [x] Add `app/demo.py` with a `FakeGmail` class that implements the methods the pipeline uses: `address`, `get_message`, `get_thread`, `add_label`, `is_escalated`, and `send_reply`.
   - [x] Make `send_reply` record the reply and return a fake send result, with no network call and no Gmail client import.
   - [x] Build a Gmail-shaped message and thread dict from a golden entry: sender, subject, body, message-id, references, threadId, labelIds, and payload.
   - [x] Add a helper that selects one golden case by name, with a default reply case.
   - [x] Keep the `email` strings and the eval behavior in `evals/golden_emails.py` unchanged.

2. Ephemeral pipeline path (risky: touches the database write path)
   - [ ] Add a `persist: bool = True` parameter to `app.pipeline.process`.
   - [ ] When `persist` is False, skip every database write: `upsert_ticket`, `save_message` for the inbound message, `save_message` for the outbound message, and `update_ticket`.
   - [ ] Keep the `gmail.add_label` and `gmail.send_reply` calls. The fake adapter makes them safe.
   - [ ] Keep the real `handle_message` path on `persist=True`, with the same behavior as today.
   - [ ] Stop for review before the next group.

3. Demo CLI
   - [ ] Add `scripts/demo.py`, runnable with `uv run python -m scripts.demo <name>`.
   - [ ] Accept a positional name or `--name`, defaulting to `board-size-90kg`.
   - [ ] Run `process(FakeGmail(...), message_id, persist=False)`.
   - [ ] Print JSON with the status and the decision: action, section, reply, reason, and proposed_action.
   - [ ] On an unknown name, print the valid names and exit with a non-zero code.

4. Pytest smoke test
   - [ ] Add pytest to the dev dependencies with `uv add --dev pytest`.
   - [ ] Add `tests/conftest.py` that sets dummy environment values so imports work without real secrets.
   - [ ] Add `tests/test_demo.py` that uses a fake Gmail adapter, a fake `decide`, and a fake database.
   - [ ] Assert that `process(..., persist=False)` returns `processed` with a decision.
   - [ ] Assert that `upsert_ticket`, `save_message`, and `update_ticket` are never called.
   - [ ] Assert that the fake `send_reply` recorded one reply and that no real send happened.
