"""One Line of Earned Pride.

Writes a single pride line to $MAKEFUN_OUTPUT_DIR/entry.txt.
The line must stay within the bounty's 240-character limit.
"""

from pathlib import Path
import os

LINE = "After eleven years of night shifts, she saw her name on the roster as charge nurse \u2014 and for the first time in her career, she didn't double-check it."


def entry_path() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"


def write_line(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE, encoding="utf-8")


def main() -> None:
    # Second revision: the pride sits in the small detail — not double-checking — rather than in any fanfare.
    write_line(entry_path())


if __name__ == "__main__":
    main()
