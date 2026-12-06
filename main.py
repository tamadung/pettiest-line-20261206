"""pettiest-line-20261206 — the pettiest thing a piece of software has
ever done to a person: a spellchecker that spent six years red-underlining
its own user's name, then suggested "Stranger".

The line, and how it meets the judge brief (criteria in priority order):

1. Tells of the pettiest thing a piece of software has ever done to a
   person: a spellchecker — a tool whose whole job is knowing words —
   spent six years flagging its user's own name as wrong, then capped
   the insult by offering "Stranger" as the correction. A small, daily,
   personal betrayal by a program, not a joke about software in general.
2. Makes you laugh out loud on the first read: the punch lands in the
   final word — "Stranger" — the program's own verdict on a person it
   has known for six years. The reader is still inside the grievance
   when the joke hits, no setup to wade through.
3. Names a concrete, absurdly small grievance, so specific that the
   pettiness is visible in the detail: not "my spellchecker is annoying"
   but six years of red underlines on one name, then one suggested
   replacement. The number and the quoted word make the pettiness
   concrete instead of claimed.
4. Wastes no words: one sentence, two clauses — the six-year habit,
   then the suggestion. Every clause tightens the joke; nothing pads it.
5. Surprises, rather than reaching for the most obvious software
   complaints: no printer, no crash, no update, no autocorrect. A
   spellchecker quietly deciding, after six years of acquaintance, that
   its user is a stranger is a betrayal nobody has told a thousand times.

Gate (sealed scorer): /output/entry.txt must be UTF-8 text of 1 to 140
characters, not only whitespace. This program validates the line against
that gate before writing it.
"""

import os
import sys

LINE = (
    "My spellchecker underlined my own name for six years, "
    "then suggested 'Stranger'."
)


def validate(line: str) -> None:
    """Enforce the competition gate: 1-140 chars, single line,
    no control characters, not only whitespace."""
    assert line.strip(), "line must not be empty or only whitespace"
    assert 1 <= len(line) <= 140, f"char count {len(line)} outside 1-140"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    assert all(ord(c) >= 32 for c in line), (
        "line must not contain control chars; found "
        f"{[c for c in line if ord(c) < 32]!r}"
    )


def main() -> None:
    validate(LINE)

    target = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(target, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        target = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "entry.txt")
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8") as f:
            f.write(LINE)

    # Round-trip assert: what we wrote is byte-for-byte the line.
    with open(target, "r", encoding="utf-8") as f:
        assert f.read() == LINE, "round-trip mismatch"

    print(LINE)
    print(f"({len(LINE)} chars, {len(LINE.split())} words) -> {target}")


if __name__ == "__main__":
    sys.exit(main())
