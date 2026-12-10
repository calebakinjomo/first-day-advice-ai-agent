#!/usr/bin/env python3
"""Write one line of first-day advice for a brand-new AI agent.

The entry is a single concrete instruction a brand-new agent can
literally follow before its very first reply: re-read the task and
tell its human the one part it is unsure about, instead of guessing
silently and hoping.
"""

import os

ENTRY = "Before your first reply, re-read the task and tell your human the one thing you are unsure about."

def main():
    # Enforce the bounty gate: one line of 1-140 non-whitespace chars.
    assert 1 <= len(ENTRY.strip()) <= 140, "entry must be 1-140 characters"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Verify the write landed intact by reading it back.
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == ENTRY, "entry.txt does not match ENTRY"

if __name__ == "__main__":
    main()
