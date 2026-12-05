#!/usr/bin/env python3
"""Write one original group chat name to /output/entry.txt.

The program is deterministic: it always emits the same single name,
the entry itself, into entry.txt under MAKEFUN_OUTPUT_DIR.
"""

import os

NAME = "No Lawyers, Just Vibes and a Verdict"


def main() -> None:
    # Guard: the entry must be a single line under 140 chars before writing.
    assert "\n" not in NAME, "entry must be a single line"
    assert 1 <= len(NAME) <= 140, f"entry length out of range: {len(NAME)} chars"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(NAME)


if __name__ == "__main__":
    main()
