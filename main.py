"""Entry: a believable one-line late excuse with a real human voice."""

import os
import sys
from pathlib import Path

# Specific delay (10 minutes), specific cause (coins), and the twist is the
# passenger's politeness — apologizing to every coin — not a generic delay.
TEXT = (
    "Sorry, 10 minutes late—the bus waited while a passenger paid in "
    "coins and apologized to every single one."
)


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry = out_dir / "entry.txt"
    entry.write_text(TEXT + "\n", encoding="utf-8")
    entry.chmod(0o644)
    print(TEXT)
    return 0


if __name__ == "__main__":
    sys.exit(main())
