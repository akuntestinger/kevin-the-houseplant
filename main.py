#!/usr/bin/env python3
"""Entry for the make.fun bounty 'Sorry I'm Late: the one-line excuse contest'.

Why this line works: it is a tiny scene with a double payoff. It starts
with a mundane errand (borrowing sugar), escalates to oversharing
(a whole divorce timeline), then lands on a specific, human detail —
a houseplant named Kevin — as the very last word, so the joke keeps
growing after the sentence ends.
"""

import os
from pathlib import Path

LINE = "Sorry for the late reply — my neighbor knocked to borrow sugar and I somehow left with her whole divorce timeline and a houseplant named Kevin."


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line must be 1-160 chars, got {len(LINE)}"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    lowered = LINE.lower()
    assert "http://" not in lowered and "https://" not in lowered and "www." not in lowered, "no links allowed"
    assert "@" not in LINE, "no handles allowed"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_file = output_dir / "entry.txt"
    output_file.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(output_file, 0o644)


if __name__ == "__main__":
    main()
