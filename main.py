#!/usr/bin/env python3
"""Your Fridge Light Saw Everything at 3 A.M.

Writes one line, at most 160 characters, to /output/entry.txt:
spoken by the fridge light at 3 a.m., naming the leftover being
eaten, the excuse, and who gets blamed at breakfast.
"""

# Revised: the light speaks first person ('I lit'), the leftover,
# the whispered excuse and the breakfast blame are all named, and
# the last clause turns the excuse into the missing alibi.
LINE = (
    "I lit your sister's last birthday-cake slice at 3am; you "
    "whispered 'just evening the edge,' blamed Dad at breakfast "
    "— edge gone, alibi too."
)

import os


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 160, f"line is {len(text)} chars"
    assert "\n" not in text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
