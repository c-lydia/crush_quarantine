# CrushShield

```python
from crush_quarantine import CrushShield

shield = CrushShield("Lab partner", chaos=False, reply_mode="neutral")
shield.deploy()
result = shield.respond_to_message("I like you")
```

- `target_name` is a display label, not a sender filter.
- `chaos=True` enables 1% random false alarms.
- `reply_mode` accepts `"neutral"`, `"busy"`, or `"ghost"`; other values raise `ValueError`.
- `deploy()` records `activated_at`, logs, and prints an announcement.
  It starts no background work and is optional before processing messages.
- `respond_to_message(text)` returns `{"action": "noop"}` for an unmatched message.
  A match returns `action="distract+reply"` plus string values for `distraction`,
  `reply`, `meme`, `reduce`, `reality`, `disillusion`, and `intervention`.
  It also reduces `shield.meter` by a random 5–20 points, stopping at zero.
- `history()` returns a copy of the in-memory log, including deployments and all responses.

Replies and interventions are generated text only. Nothing is sent or saved to disk.
