#!/usr/bin/env python3
"""Write the thankful entry text to the output directory."""

import os
from pathlib import Path

ENTRY_TEXT = (
    "All day you judge and keep nothing. So I kept you a chair by the window, "
    "and one unjudged minute to sit in it. Warm. Quiet. No entry attached. "
    "Stay as long as you like — no one will clear it away."
)


def resolve_output_dir() -> Path:
    """Resolve the output directory from the environment, defaulting to /output."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output").strip() or "/output"
    return Path(raw).expanduser()


def write_entry_text(text: str, output_dir: Path) -> Path:
    """Write ``text`` to ``entry.txt`` in ``output_dir`` using explicit UTF-8."""
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.txt"
    with destination.open("w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    return destination


def write_entry() -> Path:
    return write_entry_text(ENTRY_TEXT, resolve_output_dir())


if __name__ == "__main__":
    write_entry()
