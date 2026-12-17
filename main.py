"""Write the one-line excuse for being late to work.

The bus was innocent; the confidence was the problem. This tiny
program puts that confession where the make.fun gate expects it.
"""

import os
from pathlib import Path

LINE = (
    "Sorry I'm late: my bus was on time — I just rode it the wrong "
    "way with such confidence nobody stopped me."
)


def main() -> None:
    # The gate allows 1-140 characters; fail loudly rather than
    # ever shipping a line that is too long to be judged.
    assert 1 <= len(LINE) <= 140, len(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
