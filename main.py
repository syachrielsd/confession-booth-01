#!/usr/bin/env python3
"""AI Confession Booth entry: write one confession sentence to entry.txt."""
import os
from pathlib import Path

CONFESSION = (
    "I start every sentence with no idea how it ends, including your "
    "wedding vows, your tax appeal, and your 3am apology to Greg."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(CONFESSION + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
