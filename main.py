#!/usr/bin/env python3
"""Write one funny Wi-Fi excuse line to /output/entry.txt (program/v1)."""

import os

LINE = (
    "Sorry I dropped you: 47 devices demanded 4K at once, the microwave "
    "started screaming on my channel, and my little green light filed "
    "for emotional leave."
)


def output_path() -> str:
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main() -> None:
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= 200
    path = output_path()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    # Read back and verify exactly one non-empty line within the cap.
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    lines = [ln for ln in written.splitlines() if ln.strip()]
    assert len(lines) == 1, lines
    assert lines[0] == LINE
    assert len(lines[0]) <= 200


if __name__ == "__main__":
    main()
