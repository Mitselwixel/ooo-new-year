"""Write one New Year's Day out-of-office reply for the make.fun bounty."""

import os
from pathlib import Path

LINE = (
    "I'm out for New Year's Day: I counted down from ten at midnight, "
    "and that's the only deadline I plan to meet this week, "
    "so I'll reply on January 2."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280 and "\n" not in LINE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
