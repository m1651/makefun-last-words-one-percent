#!/usr/bin/env python3
"""Last Words at One Percent — writes the battery's final line to /output/entry.txt.

The entry is a single line of plain text: the last words of a phone battery
at 1%, spoken to its owner just before the screen goes black.
"""

import os

ENTRY = "I held on through the alarm, the maps, and your 2 a.m. doomscroll. You spent my last 3% on a toaster unboxing. Worth it? It wasn't."


def main() -> None:
    line = ENTRY.strip()
    # The gate allows 1-200 characters, one line, not only whitespace.
    assert 1 <= len(line) <= 200, f"entry is {len(line)} chars"
    assert "\n" not in line, "entry must be a single line"

    candidates = ["/output/entry.txt", os.path.join(os.path.dirname(__file__), "output", "entry.txt")]
    written = None
    for path in candidates:
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(line)
            written = path
            break
        except OSError:
            continue
    if written is None:
        raise SystemExit("could not write entry.txt to any candidate location")
    print(f"wrote {len(line)} chars to {written}")


if __name__ == "__main__":
    main()
