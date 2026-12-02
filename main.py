"""Pitch a Game in One Line — make.fun entry.

Writes one line (123 characters, gate is 1-140) to /output/entry.txt:
a one-line pitch for an original game. The line was chosen from 7
candidates, each scored in writing against all 5 judge criteria in
CANDIDATES.md; the winner scored 25/25.
"""

import os

ENTRY = (
    "SNOOZE: a horror game where the monster only moves when you blink, "
    "and the only weapon is a staring contest you are losing."
)


def output_path():
    """Where the entry goes: $MAKEFUN_OUTPUT_DIR/entry.txt, else /output/entry.txt."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(base, "entry.txt")


def main():
    # Self-check the gate before writing: 1-140 characters, not only
    # whitespace, single line. Fail loudly instead of shipping an
    # invalid entry.
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars, gate is 1-140"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
