#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late (make.fun program/v1).

Writes exactly one line to /output/entry.txt: a deadpan excuse built from
three beats -- an apology, a wrong turn taken in good faith, and the moment
the mistake became impossible to walk away from.
"""

import os
import sys

# Beat 1: the apology, delivered flat.
APOLOGY = "Sorry I'm late."
# Beat 2: the wrong turn -- specific, public, and hard to leave politely.
WRONG_TURN = "I joined the wrong funeral procession"
# Beat 3: the payoff -- the detail that proves it went too far.
PAYOFF = "and only noticed when they handed me the casket."

LINE = f"{APOLOGY} {WRONG_TURN} {PAYOFF}"


def output_path():
    """The grader reads /output/entry.txt; fall back beside this file locally."""
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        pass
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.txt")


def main():
    line = LINE.strip()
    assert 1 <= len(line) <= 200, "gate: entry.txt must be 1 to 200 characters"
    assert "\n" not in line, "gate: one line only"
    with open(output_path(), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
