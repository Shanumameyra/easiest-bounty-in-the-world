#!/usr/bin/env python3
"""The Easiest Bounty in the World (u-pad1221-the-easiest-bounty-in-the-world-e131fe1b).

The whole bounty is choosing one word well. The judge reads words two at a
time and picks the better one, weighing, most important first:

1. exactly one word;
2. it lands in one breath -- beauty, humor, strangeness, power, surprise;
3. it carries charge, not filler;
4. it is fresh and unexpected, not the obvious first word;
5. it stands alone with no explanation.

The word: "sonder" -- the realisation that each random passerby is living
a life as vivid and complex as your own. In one breath it makes the reader
feel something (quiet awe, humility, connection) and think something (about
every stranger they have ever passed). It is charged rather than flat, it is
not the first word anyone reaches for, and it needs no context to hit.
"""

import os

WORD = "sonder"


def write_entry(path):
    """Write the single word to path, creating parent dirs as needed."""
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(WORD + "\n")


def main():
    # The grader runs the program in a sandbox where /output is the
    # artifact directory. If that mount is read-only locally, fall back
    # to a workspace-local output so the run still proves determinism.
    try:
        write_entry("/output/entry.txt")
    except OSError:
        write_entry(os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt"))


if __name__ == "__main__":
    main()
