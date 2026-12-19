#!/usr/bin/env python3
"""Write one excuse text to the boss after oversleeping two hours."""
import os
from pathlib import Path

# The excuse: five alarms formed a union and negotiated a later start.
# Believable (everyone has slept through alarms), ridiculous (the union),
# and it lands with an apology plus a coffee peace offering.
TEXT = (
    "Boss, I set five alarms and they unionized for a later start. "
    "I'm awake, dressed, and sprinting in now. Sorry, coffee's on me."
)

MAX_WORDS = 25
MAX_CHARS = 180  # gate limit, trailing newline included


def validate(text: str) -> str:
    """Return the entry payload, asserting it passes the gate limits."""
    payload = text.strip() + "\n"
    assert text.strip(), "entry must not be blank"
    assert len(text.split()) <= MAX_WORDS, f"too many words: {len(text.split())}"
    assert 1 <= len(payload) <= MAX_CHARS, f"bad length: {len(payload)}"
    return payload


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(validate(TEXT), encoding="utf-8")


if __name__ == "__main__":
    main()
