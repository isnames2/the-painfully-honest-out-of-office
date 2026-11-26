#!/usr/bin/env python3
"""The Painfully Honest Out-of-Office — make.fun entry.

Writes one out-of-office auto-reply (<=200 characters, one sentence)
to $MAKEFUN_OUTPUT_DIR/entry.txt. Pure standard library only.
"""

import os
from pathlib import Path

ENTRY = (
    # Gate: one sentence, 1-200 characters (153 here).
    "I'm out of office until Monday. Your email is now one of 847 "
    "unread messages, and I will reply with genuine enthusiasm — "
    "right after the 846 ahead of it."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
