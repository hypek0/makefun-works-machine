#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse.

Writes one line to /output/entry.txt: the excuse right after
"it works on my machine" when the thing fails everywhere else.
"""

import os

LINE = "It works on my machine \u2014 my hosts file points the API at localhost. Production points it at the real one, which died at 3:04 a.m. while the intern was on call."


def main():
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
