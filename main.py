"""Funniest One-Line World Prediction for 2030.

Writes exactly one plain-text line to entry.txt inside
MAKEFUN_OUTPUT_DIR (falling back to /output), as the bounty requires:
UTF-8, English, safe for work, at most 180 characters, one line.
"""

import os

# Final prediction, polished from the first draft: the rule of three
# (ex, landlord, mother) sets up the punch, the em dash gives it a
# beat, and "politely" makes the doorbell's loyalty the joke. It is
# an ordinary 2030 detail (face-recognizing doorbells already exist)
# pushed one eerie, believable step further.
ENTRY = (
    "By 2030, your doorbell will recognize your ex, your landlord, "
    "and your mother \u2014 and for all three, it will politely "
    "pretend nobody is home."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
