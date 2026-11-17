"""Extremely unscientific crush detection. Now with fewer false alarms."""

import random
import re

CRUSH_KEYWORDS = {
    r"\bcrush\b",
    r"\blike you\b",
    r"\bso cute\b",
    r"\bfall(?:ing)? for (?:you|him|her|them)\b",
    r"\blove\b",
    r"\bbutterflies\b"
}


def detect_crush(text: str, *, chaos: bool = False) -> bool:
    """Match keywords; chaos mode adds a 1% chance of a false alarm."""
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    text = " ".join(text.lower().split())

    for kw in CRUSH_KEYWORDS:
        if re.search(kw, text):
            return True

    return chaos and random.random() < 0.01
