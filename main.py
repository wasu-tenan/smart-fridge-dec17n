"""Write the smart fridge's 2 AM group-chat line to entry.txt.

The entry is one sentence (118 of the 180 allowed characters): a named
human, the fourth opening at an exact time, a counted snack, an exact
staring duration, and the punchline saved for the final word.
"""

import os
from pathlib import Path

ENTRY = (
    "Mom opened me a fourth time at 2:04 a.m., stared at 11 loose "
    "grapes for 40 seconds, then left like they owed her rent."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

# Entry checked against the 180-character gate before submission.
