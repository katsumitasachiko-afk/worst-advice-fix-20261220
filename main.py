#!/usr/bin/env python3
"""Write the competition entry line to $MAKEFUN_OUTPUT_DIR/entry.txt.

Competition: One Line: The Worst Advice You Ever Actually Followed
(u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460).

Deterministic: always writes ENTRY followed by exactly one LF.
Python 3 standard library only; no network access.
"""

import os

DEFAULT_OUTPUT_DIR = "/output"
ENTRY_FILE_NAME = "entry.txt"

# House gate: /output/entry.txt must be 1-140 characters; the target band is
# 106-139 incl LF, so the entry keeps tie-break headroom below the ceiling.
GATE_MAX_CHARS = 140
TARGET_BAND_MIN = 106
TARGET_BAND_MAX = 139

# The entry: quoted bad advice actually followed, concrete cost with a working
# number (3 viewers) plus a second number that moves the consequence (2 of
# them), final clause escalating with a twist and a small confession.
# 130 characters of text; with the trailing LF: 131 bytes, within the
# 1-140 character gate (target band 106-139). Two digits = numbers>=2.
ENTRY = (
    "'Follow your passion,' said the poster above my desk, so I quit to "
    "stream chess; my record is 3 viewers, and my mom was 2 of them."
)


def entry_line() -> str:
    """Return the entry text: exactly one line ending with one LF."""
    line = ENTRY + "\n"
    ceiling = min(TARGET_BAND_MAX, GATE_MAX_CHARS)
    if not TARGET_BAND_MIN <= len(line) <= ceiling:
        raise ValueError(
            "entry is %d bytes incl LF, outside the %d-%d band"
            % (len(line), TARGET_BAND_MIN, ceiling)
        )
    return line


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR)
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, ENTRY_FILE_NAME)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry_line())


if __name__ == "__main__":
    main()
