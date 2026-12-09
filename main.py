"""Write the funniest excuse for missing a deadline to /output/entry.txt.

Pure Python 3.13 standard library only. Deterministic: every run writes
the exact same bytes.
"""

import os

# The line: one sentence, specific, unexpected, sayable out loud.
EXCUSE = "I was three slides from done when my neighbour's goat ate my extension cord."

OUTPUT_PATH = "/output/entry.txt"

MAX_CHARS = 140
TERMINATORS = ".?!"


def validate(line):
    """Check the line meets the gate: 1-140 chars, exactly one sentence."""
    if not line or line != line.strip():
        raise ValueError("line must be non-empty and have no surrounding whitespace")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError("line must be 1-%d characters, got %d" % (MAX_CHARS, len(line)))
    terminators = sum(line.count(t) for t in TERMINATORS)
    if terminators != 1 or not line.endswith("."):
        raise ValueError("line must be exactly one sentence ending in a full stop")


def main():
    validate(EXCUSE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
