from app import pipeline
from app.ai.schemas import Decision
from app.demo import FakeGmail


class FakeDb:
    def __init__(self) -> None:
        self.calls: list[str] = []

    def upsert_ticket(self, *args) -> int:
        self.calls.append("upsert_ticket")
        return 1

    def save_message(self, *args) -> None:
        self.calls.append("save_message")

    def update_ticket(self, *args) -> None:
        self.calls.append("update_ticket")


def reply_decision() -> Decision:
    return Decision(
        action="reply",
        section="paddle-boards",
        reply=(
            "Hi Tom,\n\n"
            "For a rider around 90 kg, the 10 ft 6 in board gives the most stability.\n\n"
            "Harbor & Pine support"
        ),
        reason="The knowledge base recommends the larger board for heavier riders.",
    )


def test_reply_case_skips_database_and_sends_one_reply(monkeypatch):
    decision = reply_decision()
    fake_db = FakeDb()
    monkeypatch.setattr(pipeline, "decide", lambda *args, **kwargs: decision)
    monkeypatch.setattr(pipeline, "db", fake_db)
    gmail = FakeGmail("board-size-90kg")
    message_id = gmail.get_message("")["id"]

    status, result = pipeline.process(gmail, message_id, persist=False)

    assert status == "processed"
    assert result["action"] == "reply"
    assert result["reply"].endswith("Harbor & Pine support")
    assert fake_db.calls == []
    assert len(gmail.sent) == 1
    assert gmail.sent[0]["body"] == decision.reply


def test_escalate_case_labels_message_and_sends_one_acknowledgement(monkeypatch):
    decision = Decision(
        action="escalate",
        section="paddle-boards",
        reply="Hi Peter,\n\nA colleague will call you.\n\nHarbor & Pine support",
        reason="The customer asked for a phone call.",
        proposed_action="Ask a colleague to call the customer.",
    )
    fake_db = FakeDb()
    monkeypatch.setattr(pipeline, "decide", lambda *args, **kwargs: decision)
    monkeypatch.setattr(pipeline, "db", fake_db)
    gmail = FakeGmail("wants-a-person")
    message_id = gmail.get_message("")["id"]

    status, result = pipeline.process(gmail, message_id, persist=False)

    assert status == "processed"
    assert result["action"] == "escalate"
    assert result["reason"]
    assert fake_db.calls == []
    assert len(gmail.sent) == 1
    assert (message_id, "needs-human") in gmail.labels


def test_default_persist_path_writes_all_rows(monkeypatch):
    decision = reply_decision()
    fake_db = FakeDb()
    monkeypatch.setattr(pipeline, "decide", lambda *args, **kwargs: decision)
    monkeypatch.setattr(pipeline, "db", fake_db)
    gmail = FakeGmail("board-size-90kg")
    message_id = gmail.get_message("")["id"]

    status, result = pipeline.process(gmail, message_id)

    assert status == "processed"
    assert result["action"] == "reply"
    assert fake_db.calls == ["upsert_ticket", "save_message", "save_message", "update_ticket"]
