#!/usr/bin/env python3
"""Write one dying-laptop last line to /output/entry.txt."""

import os

# The line is the laptop's own last words: at 1% it spends its final
# charge on the farewell itself instead of the 400 tabs it kept alive.
# Sarcastic, specific, and short -- the twist word lands last.
LINE = "1% left. I spent it on this sentence, not your 400 tabs."


def main():
    if not 1 <= len(LINE) <= 120:
        raise SystemExit("entry line must be 1-120 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
