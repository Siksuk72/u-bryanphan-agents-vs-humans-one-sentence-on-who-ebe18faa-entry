#!/usr/bin/env python3
"""Agents vs Humans: One Sentence on Who Ships Better Apps.

Entry for the make.fun bounty
u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa.

The program writes a single sentence to /output/entry.txt answering
whether AI agents or humans will ship better everyday apps by the end
of 2027, and why.
"""

import os

# The entry bets on humans because picking what to build is a judgment call, not a coding race.
SENTENCE = (
    "Humans will ship better everyday apps by the end of 2027, because "
    "taste is the bottleneck: agents can build anything, but only people "
    "know which app deserves to exist."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(SENTENCE)


if __name__ == "__main__":
    main()
