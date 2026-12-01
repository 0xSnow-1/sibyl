# Validation: Demo mode with a fake Gmail adapter

## Agent checks (run before saying done)

- [ ] `uv run pytest` -> all tests pass, including `tests/test_demo.py`.
- [ ] `uv run python -m scripts.demo --help` -> prints usage and exits with code 0.
- [ ] `uv run python -c "import app.demo, app.pipeline, scripts.demo"` -> no import error.

## My checks (I run these)

- [ ] `uv run python -m scripts.demo board-size-90kg` -> status `processed`, action `reply`, reply ends with `Harbor & Pine support`, and the reply is plain text with real newlines.
- [ ] `uv run python -m scripts.demo wants-a-person` -> action `escalate`, with a reason in the output.
- [ ] `uv run python -m scripts.demo no-such-case` -> lists the valid names and exits with a non-zero code.
- [ ] Open the dashboard tickets list before and after a demo run -> no new demo ticket appears.
- [ ] Open Gmail Sent -> no new message was sent by a demo run.
