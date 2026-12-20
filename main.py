#!/usr/bin/env python3
"""Write the make.fun competition entry to $MAKEFUN_OUTPUT_DIR/entry.txt.

Competition: One Line: The Worst Advice You Ever Actually Followed
(u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460)

The entry is one physical ASCII line plus exactly one trailing LF (136
bytes incl. LF, inside the 106-139 checklist window and the 1-140 gate).
Output is deterministic: the same bytes every run. Python 3 stdlib only,
no network access.
"""

import os

OUTPUT_DIR_ENV = "MAKEFUN_OUTPUT_DIR"
DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_NAME = "entry.txt"

# Gate fix (numbers>=2): the two scene numbers are written as digits.
ENTRY = (
    "'Never pay for movers,' Dad said; I hauled our piano up 3 "
    "flights, herniated 2 discs, and now every sneeze sounds like "
    "middle C."
)


def entry_text() -> str:
    """Return the entry: one physical line plus exactly one line feed."""
    # Entry shape: quoted advice actually followed -> numbered damage ->
    # escalating twist. 129 chars incl. LF, two digit tokens (3, 2).
    return ENTRY + "\n"


def main() -> None:
    out_dir = os.environ.get(OUTPUT_DIR_ENV) or DEFAULT_OUTPUT_DIR
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUTPUT_NAME)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(entry_text())


if __name__ == "__main__":
    main()
