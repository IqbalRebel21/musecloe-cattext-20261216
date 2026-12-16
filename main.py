#!/usr/bin/env python3
"""Write one line: the funniest text a cat would send its owner at 3 A.M.

Entry for the make.fun bounty "The Funniest One-Line Text From Your Cat
at 3 A.M." The gate wants UTF-8 text of 1-120 characters, one line, in
/output/entry.txt. The house judge then compares entries in pairs on
funny payoff, human feel, originality, and specific surprise — see
candidates.md for the 18 drafts and the pairwise cut that picked this.
"""

import os

# Final polish over draft #1: explicit 3am stamp for the brief's first
# criterion, "live moth" compresses the escalation, and the closer swaps
# asking for thanks for pure cat ego — a stronger comedic payoff.
LINE = (
    "wake up, it's 3am. i brought you a live moth, it's in your "
    "slipper, and i need you to witness my greatness."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
