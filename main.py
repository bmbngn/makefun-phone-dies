"""Entry for the make.fun bounty 'Phone Dies at 1%: One-Line Joke Contest'.

Writes one deterministic line to /output/entry.txt (gate: 1-140 chars).
The joke: at 1% the hurried goodbye text turns melodramatic, while the
actual message was utterly mundane -- a gate code.
"""

import os

ENTRY = (
    "At 1% I text like a Victorian widow: 'my dearest, I'm outside the\u2014' "
    "to a friend who just needed the gate code."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()

# Revision (coordinator review, 10 Dec 2026): small field, so the line had
# to dodge the brief's own examples. Victorian-widow drama cut off by a gate
# code does that; 110/140 chars, kept.
