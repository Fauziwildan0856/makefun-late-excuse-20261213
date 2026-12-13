#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late (make.fun bounty).

Writes a single-line excuse (1-200 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt and verifies it by reading it back.
Standard library only.
"""

import os
import sys

ENTRY = (
    "Sorry I'm late: my badge clocked me in at 8:47, but the rest of me "
    "was still in the parking lot, so security has logged me as two employees."
)


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")

    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)

    with open(path, "r", encoding="utf-8") as fh:
        written = fh.read()

    checks = [
        ("exact match on read-back", written == ENTRY),
        ("single line", "\n" not in written and "\r" not in written),
        ("1-200 characters", 1 <= len(written) <= 200),
        ("mentions being late", "late" in written.lower()),
        ("keeps the badge-log timestamp", "8:47" in written),
        ("keeps the two-employees tally", "two employees" in written),
        ("no edge whitespace", written == written.strip()),
    ]
    failed = [name for name, ok in checks if not ok]
    if failed:
        print(f"FAIL: {', '.join(failed)}", file=sys.stderr)
        return 1

    print(ENTRY)
    print(f"{len(ENTRY)} characters")
    return 0


if __name__ == "__main__":
    sys.exit(main())
