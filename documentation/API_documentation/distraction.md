# distraction.py

Provides **distraction activities** to deflect attention from crush messages and keep the Crush Meter under control.

---

## Constants

`DISTRACTIONS`

A list of **focus-oriented activities** used to redirect your attention when a crush message is detected.  

Used by `generate_distraction()` to randomly select an activity.  

Examples:

- `"Solder your STM32 or ESP32 project"`
- `"Solve your TD"`
- `"Go for a long walk between buildings"`
- `"Debug some FreeRTOS configs"`
- `"Organize microcontroller parts"`
- `"Config your WiFi router"`
- `"Setup that firewall"`
- `"Cook instant noodles and reflect"`
- `"Learn OOP"`
- `"Write TP reports"`

---

## Functions

`generate_distraction() -> str`

Returns a random distraction activity to redirect focus from a crush.  

Example:

```python
from crush_quarantine.distraction import generate_distraction

activity = generate_distraction()
print(activity)
# "Solve your TD"
```
