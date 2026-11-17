# Small API guide

See the [README](../README.md) for installation and a complete shield example.
All these helpers can be imported directly from `crush_quarantine`.

| Helper | What it does |
| --- | --- |
| `CrushShield(target_name, *, chaos=False, reply_mode="neutral")` | Combines the helpers and keeps a session log. |
| `detect_crush(text, *, chaos=False)` | Returns whether keywords match; optional chaos adds 1% false alarms. |
| `generate_distraction()` | Picks a random task to do instead of daydreaming. |
| `CrushMeter(target, level=100)` | Tracks a pretend crush level from 0 to 100. |
| `reality_check()` | Picks a reality check. |
| `disillusionment()` | Picks a silly roast. |
| `auto_reply(mode="neutral")` | Suggests a neutral, busy, or ghost reply. |
| `memetic_countermeasure()` | Returns an ASCII meme. |
| `summon_friend_intervention()` | Returns a friend-style reminder. No friends are contacted. |

## Meter

```python
from crush_quarantine import CrushMeter

meter = CrushMeter("Lab partner", level=50)
print(meter.reduce(10))  # Crush level reduced by 10%, current: 40%
print(meter.boost(5))    # Crush level increased by 5%, current: 45%
print(meter.status())   # Careful, feelings rising
```

Omit the amount for a random reduction of 5–20 or boost of 5–15.
Amounts must be nonnegative integers; changes stop at 0 and 100.
The returned message reports the actual change.

## Customize the jokes

Append to the module lists for the current process:

```python
from crush_quarantine.distraction import DISTRACTIONS

DISTRACTIONS.append("Finally finish that side project")
```

`crush_quarantine.reality` also exposes `REALITY_CHECKS`, `DISILLUSIONS`,
`NEUTRAL_REPLIES`, `MEMES`, and `INTERVENTIONS`. Keep each list nonempty.
