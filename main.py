#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open -- make.fun entry.

Writes a single forecast line (at most 140 characters) about how
chaotic the 2027 economic crisis will be, to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR). Deterministic: no network, no randomness,
no clock.
"""
import os

ENTRY_TEXT = "March 2027: the ATM on 5th Street runs dry by noon, eggs hit $14 a dozen, and a dad in line just laughs: 'So much for the college fund.'"
# Why this line: a concrete scene you can photograph (an ATM dry by
# noon), a hard number (eggs at $14 a dozen, the classic inflation
# tell), and a line a real person would actually say out loud in the
# checkout queue -- the college fund turned into a grocery run.
# Anchored to March 2027, 136 characters, inside the 140 limit.


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)
    os.chmod(path, 0o644)
    print(ENTRY_TEXT)


if __name__ == "__main__":
    main()
