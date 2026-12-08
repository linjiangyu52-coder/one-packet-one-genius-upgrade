#!/usr/bin/env python3
"""One Packet, One Genius Upgrade.

Writes one vivid sentence to /output/entry.txt: the single best
real-world upgrade that turns a packet of instant noodles into a
restaurant-grade bowl.

The trick: cook the block in barely enough water so the liquor turns
starchy, then reduce that liquor with the seasoning sachet and a knob
of butter. The starch emulsifies the butter into a lacquer that clings
to every strand -- the pasta-water technique, applied to instant
noodles, no egg, cheese or chilli oil in sight.
"""

import os

MAX_CHARS = 180

SENTENCE = (
    "Boil the block in barely enough water, then reduce the starchy "
    "liquor with the sachet and a knob of butter until it lacquers "
    "every strand glossy, salty and steaming."
)


def check_gate(text):
    """Mirror the competition gate: 1-180 UTF-8 chars, not only whitespace."""
    if not text.strip():
        raise SystemExit("gate fail: entry is empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            "gate fail: entry is %d chars, over the %d limit"
            % (len(text), MAX_CHARS)
        )
    if text.strip().count(".") != 1 or not text.strip().endswith("."):
        raise SystemExit("gate fail: entry must be exactly one sentence")


def main():
    check_gate(SENTENCE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    print(SENTENCE)
    print("chars:", len(SENTENCE))
    print("gate: pass (1 sentence, %d/180 chars)" % len(SENTENCE))


if __name__ == "__main__":
    main()
