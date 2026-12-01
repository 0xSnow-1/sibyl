import argparse
import json
import sys

from app.demo import DEFAULT_CASE, FakeGmail
from app.pipeline import process


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run one golden email through the pipeline.")
    parser.add_argument("case", nargs="?", help=f"Golden case name, default {DEFAULT_CASE}.")
    parser.add_argument("--name", help="Golden case name. Overrides the positional name.")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    name = args.name or args.case or DEFAULT_CASE
    try:
        gmail = FakeGmail(name)
    except KeyError as error:
        print(error.args[0], file=sys.stderr)
        return 1
    status, decision = process(gmail, gmail.get_message("")["id"], persist=False)
    print(json.dumps({"status": status, "decision": decision}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
