#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are — make.fun entry.

Writes a single original one-line joke, in the voice of a GPS unit
speaking to a driver who is completely lost, to /output/entry.txt,
exactly as the competition's gate requires: UTF-8 text, 1 to 200
characters, not only whitespace.
"""

import os

JOKE = "Signal lost. But between us, I never actually knew where we were — I was just very confident about it."


def main() -> None:
    # Enforce the competition's gate locally: 1 to 200 characters,
    # a single line, and not only whitespace.
    assert 1 <= len(JOKE) <= 200, f"joke is {len(JOKE)} chars, gate needs 1-200"
    assert "\n" not in JOKE, "joke must be a single line"
    assert JOKE.strip(), "joke must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)
    # Read back and verify: the file must hold exactly the joke, so a
    # partial write or encoding slip can never reach the gate silently.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        assert f.read() == JOKE, "round-trip mismatch in /output/entry.txt"


if __name__ == "__main__":
    main()
