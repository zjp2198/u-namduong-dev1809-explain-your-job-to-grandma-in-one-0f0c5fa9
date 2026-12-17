#!/usr/bin/env python3
"""Explain Your Job to Grandma in One Line entry.

Writes one sentence, at most 25 words, explaining a modern job so a
grandmother both understands it and laughs. The job is AI trainer;
the comparison is a kitchen-table one she already knows -- a parrot
that repeats words back -- and the laugh is the part of the job no
brochure mentions: apologizing when the parrot invents things.
Deterministic, standard library only.
"""
import os
import sys

# Revised against four other candidates (babysitting computers, a
# photo warehouse that sneezes, a bank-door lock, gossip called
# marketing): those explain their jobs, but only the parrot makes
# the comparison itself do the explaining -- teaching something that
# talks back is the job -- and "makes things up" says hallucination
# in words a grandma needs no glossary for. Naming the job first
# ("I'm an AI trainer") keeps it an explanation, not just a joke.
LINE = (
    "Grandma, I'm an AI trainer: I teach a very fast parrot to "
    "answer letters politely, then apologize when it makes things up."
)


def main() -> None:
    # Gate self-check: 1-200 characters, not blank, one line, and
    # the judge's own cap of one sentence in at most 25 words.
    assert 1 <= len(LINE) <= 200 and LINE.strip() and "\n" not in LINE
    assert len(LINE.split()) <= 25 and LINE.endswith(".")
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
