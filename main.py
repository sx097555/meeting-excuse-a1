"""Meeting excuse generator.

Writes a single-line excuse for skipping a meeting (1-140 chars)
to /output/entry.txt. The joke is a deadpan, oddly specific one:
a leak that only shows up when strangers are in the house, so the
plumber needs the excuse-giver to stay home and be the stranger
today. Absurd premise, flat delivery, one tight punchline.
"""

import os

# The excuse: a leak with very particular social anxiety.
EXCUSE = (
    "I can't make it — my plumber is coming to fix a leak that only "
    "shows up when strangers are in the house. Today, the stranger is me."
)

MAX_LENGTH = 140
OUTPUT_PATH = "/output/entry.txt"


def compose_excuse():
    """Return the excuse as one line, enforcing the 140-char limit."""
    excuse = " ".join(EXCUSE.split())
    if not 1 <= len(excuse) <= MAX_LENGTH:
        raise ValueError(
            f"Excuse is {len(excuse)} chars, outside the 1-{MAX_LENGTH} range"
        )
    return excuse


def main():
    excuse = compose_excuse()
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(excuse)


if __name__ == "__main__":
    main()
