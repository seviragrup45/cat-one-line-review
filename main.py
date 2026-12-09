#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices — make.fun entry.

Writes one line, at most 199 characters: the review a cat would write
about its human's life choices, in the cat's own voice. Text only, no
music, no depiction of living beings. Deterministic: no network, no
randomness, the same text on every run.
"""
import os

ENTRY = (
    "Two stars: my human works all day to buy food he never eats with me, "
    "then cries into my fur about a woman who never once opened a tin."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 199, f"entry must be 1-199 characters, got {len(text)}"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
