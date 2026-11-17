# detect_crush

```python
from crush_quarantine import detect_crush

detect_crush("I have butterflies")        # True
detect_crush("Let's debug the STM32")     # False
detect_crush("Let's study", chaos=True)  # 1% chance of True
```

`detect_crush(text, *, chaos=False) -> bool` matches case-insensitive keywords
with word boundaries. Repeated whitespace is normalized.
Patterns include “crush”, “like you”, “so cute”, “love”, “butterflies”,
and “fall/falling for you/him/her/them”.

No random false alarms occur unless chaos is enabled. Non-string input raises
`TypeError`. This is keyword matching: it does not understand context or negation.

The module's `CRUSH_KEYWORDS` set contains the regular expressions.
