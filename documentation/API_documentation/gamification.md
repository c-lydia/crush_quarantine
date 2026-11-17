# CrushMeter

`CrushMeter(target, level=100)` tracks a pretend crush percentage.
Starting levels must be integers from 0 to 100.

| Method | Behavior |
| --- | --- |
| `reduce(amount=None)` | Subtracts the amount, or a random 5–20. Stops at 0. |
| `boost(amount=None)` | Adds the amount, or a random 5–15. Stops at 100. |
| `status()` | Returns the status below. |

Both changes return a string reporting the actual change and current level.
Explicit amounts must be nonnegative integers; zero is allowed.
Invalid types (including booleans) raise `TypeError`; negative amounts
or starting levels outside 0–100 raise `ValueError`.

| Level | Status |
| --- | --- |
| 0 | Immunity achieved! No more crush |
| 1–29 | You're in control |
| 30–69 | Careful, feelings rising |
| 70–100 | Critical simp levels detected! |
