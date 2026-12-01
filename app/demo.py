import base64

from evals.golden_emails import GOLDEN_EMAILS

DEMO_ADDRESS = "support@harbor-pine.example"
DEFAULT_CASE = "board-size-90kg"
ESCALATED_LABEL = "needs-human"


def case_names() -> list[str]:
    return [case["name"] for case in GOLDEN_EMAILS]


def get_case(name: str = DEFAULT_CASE) -> dict:
    for case in GOLDEN_EMAILS:
        if case["name"] == name:
            return case
    raise KeyError(f"Unknown case {name!r}. Valid names: {', '.join(case_names())}")


def _parse_email(email: str) -> tuple[str, str, str]:
    subject_line, _, rest = email.partition("\n\n")
    customer_line, _, body = rest.partition("\n")
    subject = subject_line.removeprefix("Subject: ")
    sender = customer_line.removeprefix("Customer (").removesuffix("):")
    return sender, subject, body


def build_message(case: dict, own_address: str = DEMO_ADDRESS) -> dict:
    sender, subject, body = _parse_email(case["email"])
    name = case["name"]
    message_id = f"demo-message-{name}"
    thread_id = f"demo-thread-{name}"
    return {
        "id": message_id,
        "threadId": thread_id,
        "labelIds": [],
        "snippet": body[:100],
        "payload": {
            "mimeType": "text/plain",
            "filename": "",
            "headers": [
                {"name": "From", "value": sender},
                {"name": "To", "value": own_address},
                {"name": "Subject", "value": subject},
                {"name": "Message-ID", "value": f"<{name}@demo.local>"},
                {"name": "References", "value": ""},
            ],
            "body": {
                "data": base64.urlsafe_b64encode(body.encode("utf-8")).decode("ascii"),
            },
        },
    }


def build_thread(case: dict, own_address: str = DEMO_ADDRESS) -> dict:
    message = build_message(case, own_address)
    return {"id": message["threadId"], "messages": [message]}


class FakeGmail:
    def __init__(self, name: str = DEFAULT_CASE, address: str = DEMO_ADDRESS) -> None:
        self.address = address
        self.case = get_case(name)
        self.sent: list[dict] = []
        self.labels: list[tuple[str, str]] = []
        self._message = build_message(self.case, address)
        self._thread = {"id": self._message["threadId"], "messages": [self._message]}

    def get_message(self, message_id: str) -> dict:
        return self._message

    def get_thread(self, thread_id: str) -> dict:
        return self._thread

    def add_label(self, message_id: str, name: str) -> None:
        self.labels.append((message_id, name))
        self._message["labelIds"].append(name)

    def is_escalated(self, thread: dict) -> bool:
        return any(ESCALATED_LABEL in m.get("labelIds", []) for m in thread["messages"])

    def send_reply(self, message: dict, body: str) -> dict:
        result = {
            "id": f"demo-sent-{len(self.sent) + 1}",
            "threadId": message["threadId"],
        }
        self.sent.append({"message": message, "body": body})
        return result
