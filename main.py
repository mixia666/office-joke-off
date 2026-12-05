#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off.

Writes one sentence to /output/entry.txt: an original office-life joke.
The joke is fixed text assembled from named parts, so every run is
byte-for-byte identical.
"""

import os

SETUP = "Our office finally went paperless"
TWIST = "so now the printer jams digitally"
PUNCHLINE = "and IT fixes it by turning the cloud off and on again."

OUTPUT_DIR = "/output"
OUTPUT_FILE = "/output/entry.txt"


def build_entry() -> str:
    """Assemble the joke from its named parts."""
    return f"{SETUP}, {TWIST} {PUNCHLINE}"


def write_entry(line: str) -> None:
    """Write the joke to the entry file, creating the folder if needed."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(line + "\n")


def main() -> None:
    write_entry(build_entry())


if __name__ == "__main__":
    main()
