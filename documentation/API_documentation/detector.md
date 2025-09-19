# detector.py

Provides detection logic for identifying **crush-related messages** based on keywords or random chance.

---

## Constants

`CRUSH_KEYWORDS`

A set of regex patterns used to identify messages with potential crush intent.  

Examples include `"crush"`, `"like you"`, `"so cute"`, `"love"`, etc.

---

## Functions

`detect_crush(text: str) -> bool`

Detects whether a given text is **crush-related**.

- **Parameters**:  
  `text` (str): The incoming message to analyze.

- **Returns**:  
  `True` if the message matches any crush-related keyword, or (rarely) at random (`1% chance` for chaos mode).  
  `False` otherwise.

Example:

```python
from crush_quarantine.detector import detect_crush

print(detect_crush("I think I have a crush on you"))  
# True

print(detect_crush("Let's debug STM32 code together"))  
# False (unless random chance hits 1%)
```
