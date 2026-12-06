"""Hot Take entry for the make.fun bounty "Hot Take".

Writes one unhedged sentence -- the entrant's most controversial but
true take on AI coding agents -- to /output/entry.txt.

The sealed gate requires /output/entry.txt to be UTF-8 text of 1 to
199 characters, not only white space. The entry below is a single
line, a single sentence of 130 characters, with exactly one full
stop at the end and no trailing newline, so the file holds exactly
the sentence and nothing else.
"""

import os
import sys

# The point: an agent's advantage is speed, and the cost of that speed is a bug nobody spots until a senior spends days tracking it down.
# The hot take: one sentence, 130 characters, no hedging.
ENTRY = (
    "An AI coding agent will write in one afternoon the code a junior "
    "takes a week to write, and the bug a senior takes a week to find."
)


def output_path() -> str:
    """Return where the entry text goes.

    The grader sandbox provides /output. Locally that directory does
    not exist, so fall back to ./output so the program can still be
    run and checked end to end. The bytes written are identical
    either way.
    """
    preferred = "/output/entry.txt"
    if os.path.isdir("/output"):
        return preferred
    return os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        "output", "entry.txt")


def validate(text: str) -> None:
    """Enforce the gate's rules before writing anything."""
    if not 1 <= len(text) <= 199:
        raise ValueError(
            f"entry must be 1-199 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    # Exactly one sentence: one full stop, at the end.
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main() -> int:
    validate(ENTRY)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    print(f"wrote {len(ENTRY)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
