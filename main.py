#!/usr/bin/env python3
"""Write the laptop's one-line excuse to /output/entry.txt.

Deterministic, standard library only, no network, no clock, no randomness.
"""
import os

LINE = (
    "One percent. I would've lasted longer, but you've been saying "
    "'five more minutes' since noon."
)


def main() -> None:
    # The bounty gate: /output/entry.txt must be one line of UTF-8 text,
    # 1-200 characters, not only white space. Refuse anything else.
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("line must be a single line")
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        raise SystemExit(f"line is {len(LINE)} characters, outside the 1-200 gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} characters, {len(LINE.split())} words to {path}")


if __name__ == "__main__":
    main()
