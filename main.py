"""Write one late-reply excuse to $MAKEFUN_OUTPUT_DIR/entry.txt.

Candidate selection (12 drafted, scored in build-log.md against the winner
pattern: exact quote + witness proof + exact time + named second actor +
already-moved consequence + short close): the winning line is the only one
scoring full marks on all six while staying a plausible text a person would
really send. June witnesses the nod and quotes the reply back, the plate is
already set before the sender types anything, and the five-word close
("The nod was legally binding.") is the screenshot-stealable punchline.
Runners-up lost on causality (a ticket bought with no witness), tall-tale
plausibility (an alarm during wedding vows), or a cute ceiling (the cat).
"""

import os
import sys
from pathlib import Path

LINE = (
    "Sorry—I nodded at this at 7:18 so convincingly June said, "
    "'Good, tell her yes'; she's already set you a plate. "
    "The nod was legally binding."
)


def valid(line: str) -> bool:
    """Gate: UTF-8 text of 1-160 characters, one line, not only whitespace."""
    return bool(line.strip()) and "\n" not in line and 1 <= len(line) <= 160


def main() -> int:
    if not valid(LINE):
        print("entry violates the 1-160 character one-line gate", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
