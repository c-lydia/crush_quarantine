# generate_distraction

```python
from crush_quarantine import generate_distraction

print(generate_distraction())  # e.g. Debug some FreeRTOS configs
```

Returns a random string from `crush_quarantine.distraction.DISTRACTIONS`.
Append your own activities to that list to customize it for the current process.
Keep the list nonempty.
