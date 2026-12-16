"""Check selected fields in a DevHarness task handoff without printing values."""

import argparse
from pathlib import Path
import re
import sys


FIELDS = (
    "Task ID", "Status", "Owner", "Current authorized goal and decision source",
    "Allowed write paths", "Excluded paths / actions", "Acceptance criteria",
    "Next authorized action", "Minimum files to read",
)
PLACEHOLDERS = {"TO BE SET", "UNASSIGNED", "NOT ASSIGNED", "TODO", "TBD"}


def check(document):
    seen = set()
    fence = None
    for number, line in enumerate(document.splitlines(), 1):
        match = re.match(r"^ {0,3}(`{3,}|~{3,})(.*)$", line)
        if match:
            marker, tail = match.groups()
            if fence is None:
                fence = marker
            elif marker.startswith(fence) and not tail.strip():
                fence = None
            continue
        if fence or line.startswith(("    ", "\t")):
            continue
        label, separator, value = line.strip().removeprefix("- ").partition(":")
        if not separator or label not in FIELDS:
            continue
        if label in seen:
            yield f"line {number}: duplicate {label}"
        seen.add(label)
        if not value.strip() or value.strip().upper() in PLACEHOLDERS:
            yield f"line {number}: fill in {label}"
    for label in FIELDS:
        if label not in seen:
            yield f"missing field: {label}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("handoff", type=Path)
    args = parser.parse_args()
    try:
        document = args.handoff.read_text(encoding="utf-8-sig")
    except (OSError, UnicodeError):
        print("Cannot read handoff as UTF-8.", file=sys.stderr)
        return 2
    issues = list(check(document))
    if issues:
        print(*issues, sep="\n", file=sys.stderr)
        return 1
    print(f"{len(FIELDS)} fields populated. Review scope and evidence manually.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
