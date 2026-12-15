#!/usr/bin/env python3
"""Write one line: the excuse sent after missing the 9 AM call.

The joke is a self-own with clean cause and effect. Do Not Disturb
was switched on to protect the call, and it worked so well that it
protected the call from the person who was supposed to join it.
The short final sentence lands last: nothing interrupted, not even
the caller.
"""

import os
from pathlib import Path

LINE = (
    "At 8:57 I turned on Do Not Disturb so nothing could interrupt "
    "your 9 AM call. Nothing did, including me."
)


def validate(line: str) -> None:
    """Check the line against the brief before anything is written."""
    assert "\n" not in line, "the entry must be a single line"
    assert 1 <= len(line) <= 120, "the gate allows 1 to 120 characters"
    assert line.strip() == line and line, "no padding, no empty entry"
    assert line.startswith("At 8:57"), "the counted morning comes first"
    assert "Do Not Disturb" in line, "the cause is the silencer itself"
    assert "your 9 AM call" in line, "the missed call is named"
    assert line.endswith("Nothing did, including me."), "payoff last"
    lowered = line.lower()
    for worn in ("alarm", "traffic", "overslept", "snooze", "toddler"):
        assert worn not in lowered, f"worn standard: {worn}"
    assert len(line) == 104, "the final length, no drift"
    assert len(line.split()) == 20, "twenty words"


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
