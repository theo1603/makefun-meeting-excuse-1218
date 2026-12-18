#!/usr/bin/env python3
"""Write one excuse for missing a meeting to /output/entry.txt."""

import os
from pathlib import Path

# Draft candidates considered:
# - "My calendar reminded me so politely I thought it was just checking in."
# - "I joined the wrong meeting so confidently that nobody there had the
#   heart to tell me."
# - "Sorry, I was on time in my head, which sadly isn't where meetings
#   are held."
# - "Sorry, I told myself 'five more minutes' and my brain heard 'see
#   you next quarter.'"
# First version ("I remembered the meeting perfectly, just unfortunately
# at the exact moment it ended.") was relatable but mild and predictable,
# with no apology aimed at the boss. Revised line: a diligent-sounding
# setup (rehearsing) twists into a false memory, opens with "Sorry" for
# the boss, and stays crisp and natural to say out loud.

LINE = (
    "Sorry, I rehearsed this meeting in a dream and woke up "
    "convinced we'd already had it."
)


def main() -> None:
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
