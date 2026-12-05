"""Sell a Comb to a Bald Man in One Line entry.

A single sales line, at most 199 characters, that pitches a comb
to the man who needs it least: not for the hair he lost, but for
the shine he kept -- with a price and a nudge in the same breath.
Running the program writes the line verbatim to /output/entry.txt.
"""

import os

ENTRY = "Sir, this comb is not for the hair you lost — it is for the shine you kept: one stroke polishes that magnificent dome to a mirror finish, and at $4.99 it is the cheapest hat you will ever own."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
