#!/usr/bin/env python3
"""One sentence that makes a stranger smile.

Writes a single warm, witty sentence to /output/entry.txt.
The sentence is a genuine compliment wrapped in a small twist:
it pictures a kind stranger (someone who waves at dogs) and then
lets the dogs return the compliment.
"""

import os

SENTENCE = (
    "You look like the kind of person who waves at dogs, "
    "and the dogs have excellent taste."
)


def main() -> None:
    sentence = SENTENCE.strip()
    if not 1 <= len(sentence) <= 280:
        raise ValueError("entry must be 1-280 characters")
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(sentence)


if __name__ == "__main__":
    main()
