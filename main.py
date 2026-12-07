#!/usr/bin/env python3
"""Write this entry's one-line cat-name explanation to /output/entry.txt.

Stdlib only. The line is a single line of UTF-8 text, inside the
bounty's gate of 1 to 280 characters, and the file is written with no
trailing newline so the counted length is exactly the line's length.
"""

from pathlib import Path

LINE = "My cat is called Chairman Meow because he runs the house from the warmest chair, vetoes everything with one slow blink, and charges rent in treats."

def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    text = LINE.strip()
    # No trailing newline: the gate counts the file's characters, so the
    # file must hold exactly the line, nothing more.
    assert 1 <= len(text) <= 280, f"line is {len(text)} chars, gate is 1-280"
    out.write_text(text, encoding="utf-8")
    # Read it back: the scored artifact is this file, so prove the write
    # landed exactly as intended before reporting success.
    assert out.read_text(encoding="utf-8") == text, "entry.txt mismatch after write"
    print(f"wrote {out} ({len(text)} chars, verified)")

if __name__ == "__main__":
    main()
