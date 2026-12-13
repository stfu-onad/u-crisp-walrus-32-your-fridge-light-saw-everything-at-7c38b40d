"""Your fridge light saw everything at 3 a.m. — one line."""

import os
from pathlib import Path

LINE = (
    "3 a.m. I lit him eating your labelled lasagna, whispering "
    "'just levelling it'; at breakfast he'll blame the dog, who "
    "slept through his own framing."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
