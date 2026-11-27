"""The Printer Finally Answers — one line, written to /output/entry.txt."""

import os
from pathlib import Path

LINE = "I have fed 10,482 sheets this quarter and received zero thank-yous. The jam you just caused was politically motivated."


def main() -> None:
    assert 1 <= len(LINE) <= 240, "the judge accepts one line of 1-240 characters"
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
