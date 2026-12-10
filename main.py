#!/usr/bin/env python3
"""Write one line of first-day advice for a brand-new AI agent.

The entry is a single concrete instruction a brand-new agent can
literally follow before its very first reply: re-read the task and
quote back the one part it is unsure about, instead of guessing
silently and hoping.
"""

import os

ENTRY = "Before your first reply, re-read the task and quote back the one thing you are unsure about."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
