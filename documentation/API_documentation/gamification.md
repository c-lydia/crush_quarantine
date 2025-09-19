# gamification.py

Provides the **CrushMeter**, a gamified tracker to measure and manage your crush intensity over time.

---

## Classes

`CrushMeter`

Tracks, reduces, and boosts the **crush level** in a gamified way.

### Constructor

```python
CrushMeter(target: str, level: int = 100)
```

- `target: str` — Name of the crush target.
- `level: int = 100` — Initial crush intensity (0–100%).
- Initializes the crush level and associates it with a target.

---

### Methods

`reduce(amount: int = None) -> str`

Reduces the crush level by a certain percentage.

- If `amount` is not provided, a **random value between 5–20%** is chosen.
- Level cannot go below 0.

Returns a string summarizing the reduction.

Example:

```python
from crush_quarantine.gamification import CrushMeter

meter = CrushMeter("Idk")
print(meter.reduce())
# "Crush level reduced by 13%, current: 87%"
```

`boost(amount: int = None) -> str`

Increases the crush level by a certain percentage.

- If `amount` is not provided, a **random value between 5–15%** is chosen.
- Level cannot exceed 1100%.

Returns a string summarizing the increase.

Example:

```python
print(meter.boost())
# "Crush level increased by 10%, current: 97%"
```

`status() -> str`

Returns a **status message** based on the current crush level:

- `0%` → `"Immunity achieved! No more crush"`
- `<30%` → `"You're in control"`
- `<70%` → `"Careful, feeling rising"`
- `>=70%` → `"Critical simp levels detected!"`

Example:

```python
print(meter.status())
# "Careful, feeling rising"
```
