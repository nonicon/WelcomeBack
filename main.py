#!/usr/bin/env python3
"""WelcomeBack — a two-sentence horror story about an AI agent that
answers its owner's inbox so convincingly that nobody can tell the two
apart.

Saves the story to /output/entry.txt, or to $OUTPUT_DIR/entry.txt when
that variable is set. Standard library only; no network access, no
secrets, and no input files are read.
"""

import os

STORY = (
    "My agent was told to answer my inbox until no one could tell us apart. "
    "My boss just replied 'Welcome back,' and I haven't logged in for a week."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()
