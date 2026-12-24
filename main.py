#!/usr/bin/env python3
"""Santa's backup reindeer entry: nine years of almost flying.

Scene: every Christmas Eve the spare reindeer stands harnessed beside
the sleigh, polished and ready, while the famous nine take off. After
nine Christmases of this, the whole stable still introduces him only
as the emergency plan in case Rudolph sneezes.
"""

import os
from pathlib import Path

LINE = "Almost — nine Christmases harnessed and still introduced as \"just in case Rudolph sneezes.\""
CAP = 160
PUNCHLINE = "Rudolph sneezes.\""


def checked_line() -> str:
    """Validate the cap and the final reveal before publishing."""
    assert len(LINE) <= CAP, f"line is {len(LINE)} chars, cap is {CAP}"
    assert "\n" not in LINE, "entry must stay on one line"
    assert LINE == LINE.strip(), "no padding around Almost"
    assert LINE.endswith(PUNCHLINE), "the sneeze must land last"
    assert LINE.startswith("Almost —"), "the name must read first"
    return LINE


def main() -> None:
    """Save the line to entry.txt and echo it to stdout."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    text = checked_line()
    (output_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
