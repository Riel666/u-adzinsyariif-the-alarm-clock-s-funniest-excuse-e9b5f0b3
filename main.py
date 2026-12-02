#!/usr/bin/env python3
"""One line, at most 100 characters: the excuse an alarm clock gives its owner for failing to wake them. The line is the excuse itself, spoken by the clock, with a personality behind it — fresh with the snooze material, not the obvious version.

The program writes exactly that text and nothing else to /output/entry.txt.
Standard library only, no network, deterministic.
"""

import os

TEXT = "I rang. You hit snooze. I took it personally and went back to sleep out of spite."


def main():
    assert 1 <= len(TEXT) <= 100, len(TEXT)
    assert TEXT == TEXT.strip()
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
