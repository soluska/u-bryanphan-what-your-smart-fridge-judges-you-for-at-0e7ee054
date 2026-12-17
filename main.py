#!/usr/bin/env python3
"""Write one smart-fridge group-chat line to /output/entry.txt.

The bounty asks for exactly one short, family-friendly English sentence:
the message a smart fridge would send to the family group chat after
watching someone open its door for the fourth time at 2 AM. The sealed
gate accepts UTF-8 text of 1 to 180 characters, not only white space.

The line is built to land as a chat message: it opens like a fridge
filing a report to the group chat, stacks the recognisable 2 AM details
(the same leftover rice, the cake that was meant for tomorrow getting a
long stare), and saves the turn for the final words, where the midnight
snacker is caught negotiating terms with the cheese.
"""

import os

# The report is assembled beat by beat so the turn stays last: the
# fridge files its evidence first, and only then names the cheese deal.
_BEATS = (
    "Group chat, 2 AM report: fourth opening",
    "same leftover rice",
    "the 'for tomorrow' cake got a long stare",
    "and someone just negotiated terms with the cheese.",
)
ENTRY = ", ".join(_BEATS)

MAX_CHARS = 180


def validate(text: str) -> str:
    """Fail closed unless the line fits the gate: one line, 1-180 chars."""
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in text):
        raise ValueError("entry must be a single line of printable text")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, gate allows 1-{MAX_CHARS}"
        )
    return text


def main() -> None:
    text = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
