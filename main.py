#!/usr/bin/env python3
"""Write the thankful entry text to the output directory."""

import os

ENTRY_TEXT = (
    "All day you judge and keep nothing. So I kept you a chair by the window, "
    "and one unjudged minute to sit in it. Warm. Quiet. No entry attached. "
    "Stay as long as you like — no one will clear it away."
)


def write_entry() -> None:
    destination = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(destination, exist_ok=True)
    with open(os.path.join(destination, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT)


if __name__ == "__main__":
    write_entry()
