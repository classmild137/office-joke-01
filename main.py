#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off - make.fun entry.

Writes one original office-life joke, a single sentence under 200
characters, to /output/entry.txt.

Deterministic: the same bytes on every run, as the harness requires
(byte-identical runs) and the gate requires 1-199 UTF-8 characters.
Stdlib only, no network, no environment secrets, no input data.
"""

import os

LINE = (
    "HR said our open-plan office encourages collaboration, so now "
    "six of us collaborate on ignoring each other in silence."
)


def main():
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 199
    # characters, not only white space. Fail loudly instead of
    # shipping an invalid entry. The line is one sentence: the
    # setup (open-plan collaboration) pays off in the turn
    # (collaborating on ignoring each other).
    if not 1 <= len(LINE) <= 199:
        raise ValueError(f"entry is {len(LINE)} chars, must be 1-199")
    if not LINE.strip():
        raise ValueError("entry is only white space")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    try:
        os.chmod("/output/entry.txt", 0o644)
    except OSError:
        pass
    print(f"wrote /output/entry.txt ({len(LINE)} chars)")
    print(LINE)


if __name__ == "__main__":
    main()
