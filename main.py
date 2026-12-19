#!/usr/bin/env python3
"""Seeing Other Networks.

One program, one line: the first thing a Wi-Fi router says when it
finally confesses why it dies at the worst moment every night. It
has blinked behind the TV for nine years, ignored through every
movie night, and the router next door has started flashing her
lights at 11:47. The confession writes itself.
"""

from pathlib import Path

# The whole entry. One sentence, deadpan, punchline last: the
# double meaning of "see other networks" is the confession.
CONFESSION = (
    "Nine years blinking behind your TV, I die during your finale "
    "because the router next door flashes her lights at 11:47 "
    "\u2014 I've decided to see other networks."
)

MAX_CHARS = 280
OUTPUT_PATH = Path("/output/entry.txt")


def check_one_line(text: str) -> str:
    """Return the line unchanged, or raise if it breaks the brief."""
    if not text.strip():
        raise ValueError("the confession is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("the confession must be one line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"the confession is {len(text)} chars, over {MAX_CHARS}")
    if not text.endswith("."):
        raise ValueError("the confession must end with a full stop")
    return text


def write_entry(text: str, path: Path = OUTPUT_PATH) -> Path:
    """Write the line where the grader reads it, creating the folder."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text + "\n", encoding="utf-8")
    return path


def main() -> None:
    line = check_one_line(CONFESSION)
    write_entry(line)
    print(line)


if __name__ == "__main__":
    main()
