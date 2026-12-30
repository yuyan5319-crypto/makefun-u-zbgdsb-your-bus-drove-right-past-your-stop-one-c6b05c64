#!/usr/bin/env python3
"""The bus explains itself, in exactly one sentence."""

import os
import re
from pathlib import Path

SENTENCE = (
    "Sorry, I saw you waving, but the lady in seat four had just dinged "
    "for the next stop and, like a quiz-show contestant who had already "
    "slapped the buzzer, I felt legally bound to her ding and sailed "
    "right past yours."
)


def validate(text: str) -> None:
    """Gate checks: non-empty, 1-280 characters, exactly one sentence."""
    if not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(text)}")
    # Count sentence-ending punctuation only when followed by whitespace
    # or end-of-string, so abbreviations/domains are not miscounted.
    endings = re.findall(r"[.!?](?:\s|$)", text)
    if len(endings) != 1:
        raise ValueError(f"entry must be one sentence, found {len(endings)}")


def main() -> None:
    validate(SENTENCE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(SENTENCE, encoding="utf-8")
    # Read back and re-validate exactly what landed on disk.
    written = target.read_text(encoding="utf-8")
    if written != SENTENCE:
        raise ValueError("entry.txt does not match the intended sentence")
    validate(written)


if __name__ == "__main__":
    main()
