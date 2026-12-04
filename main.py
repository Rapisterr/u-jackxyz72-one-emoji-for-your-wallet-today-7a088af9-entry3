"""One Emoji for Your Wallet Today — entry 3.

The wallet today: drained. Not dead, not gone — just out of charge.
One glyph says it all: low battery, last red bar, payday is the charger.
"""

import os

EMOJI = "\U0001faab"  # low battery


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EMOJI)


if __name__ == "__main__":
    main()
