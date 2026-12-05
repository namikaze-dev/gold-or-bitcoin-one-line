"""Gold or Bitcoin, one year out.

A store of value has to survive a year of inflation, panic, and
headlines without losing the trust people park in it. Gold has
centuries of that trust, but it is heavy, slow to move, and its
supply still grows every year. Bitcoin caps its supply, moves
across borders in minutes, and is the asset the next generation
already reaches for first. This program writes a single line
stating that verdict, plainly and in under 140 characters.
"""

import os

# The entry: one plain-text line, gold vs Bitcoin a year from now.
TEXT = "One year out, Bitcoin beats gold as a store of value: fixed 21M supply, instant settlement, and a generation trusting code over vaults."

os.makedirs("/output", exist_ok=True)
assert 1 <= len(TEXT) <= 140, "entry must be 1-140 characters"
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT + "\n")
