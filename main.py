"""Emit the router's confession as a single line of text."""

import os
from pathlib import Path

# The grudge is petty, domestic, and entirely about being taken for granted.
CONFESSION = (
    "I kill the Wi-Fi during the final scene because you named the fridge "
    "Greg, thank Alexa by name, and still call me 'the internet box' "
    "after eight years."
)
CHARACTER_CEILING = 280


def deliver() -> None:
    if not 1 <= len(CONFESSION) <= CHARACTER_CEILING:
        raise ValueError("confession fell outside the permitted length")
    destination = Path(os.environ.get("OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(CONFESSION, encoding="utf-8")


if __name__ == "__main__":
    deliver()
