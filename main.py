"""Funniest one-line excuse for being late: the cat did it.

Writes entry.txt under MAKEFUN_OUTPUT_DIR, else /output. Gate 160.
"""

import os
from pathlib import Path

EXCUSE = (
    "My cat sat on my keys, then on my shoes, then on my dignity; "
    "negotiations took twenty minutes."
)


def main() -> None:
    if len(EXCUSE) > 160:
        raise SystemExit(len(EXCUSE))
    out = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
