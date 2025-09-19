import re
import random 

CRUSH_KEYWORDS = {
    r"\bcrush\b", 
    r"\blike you\b", 
    r"\bso cute\b",
    r"\bheard\b",
    r"\bfall\b",
    r"\blove\b",
    r"\bbutterfkies\b"
}

def detect_crush(text: str) -> bool:
    """Return True if text looks crush-related, else False"""
    text = text.lower()
    
    for kw in CRUSH_KEYWORDS:
        if re.search(kw, text):
            return True
        
    return random.random() < 0.01