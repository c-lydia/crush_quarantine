# crush_shield.py

The **main system** that deploys the Crush Shield and responds to incoming messages.

It integrates detection, distractions, memes, reality checks, and friend interventions while tracking the Crush Meter.

---

## Classes

`CrushShield`

Represents a protective shield against crush distractions for a given target

### Constructor

``` python
CrushShield(target_name: str)
```

- `target_name: str` - Name of the person to monitor crush messages for
- Initializes a `CrushMeter` and an empty action log

### Methods

`deploy()`

Activates the Crush Shield

- Sets `activated_at` timestamp
- Logs and prints a deployment message

Example:

``` python
from crush_quarantine.crush_shield import CrushShield

shield = CrushShield("Idk")
shield.deploy()
# [Fri Sep 19 00:00:00 2025] Shield deployed for Idk — distractions incoming.
```

`respond_to_message(incoming_text: str) -> dict`

Analyzes an incoming messages for potential crush content

If detected, it triggers:

- A **distraction** (`generate_distraction()`)
- A **neutral auto-reply** (`auto_reply()`)
- A **meme response** (`memetic_countermeasure()`)
- **Reality check** (`reality_check()`)
- **Disillusionment** (`disillusionment()`)
- **Friend intervention** (`summon_friend_intervention()`)
- **Crush Meter reduction** (`CrushMeter.reduce()`)

Returns a dictionary with keys:

- `"action"` - `"distract+reply"` or `"noop"`
- `"distraction"` - selected distraction string
- `"reply"` - auto-reply string
- `"meme"` - ASCII meme string
- `"reduce"` - Crush Meter reduction info
- `"reality"` - reality check string
- `"disillusion"` - disillusion message
- `"intervention"` - friend intervention message

Example:

``` python
result = shield.respond_to_message("I think I might have a crush on you...")
print(result["action"])
# "distract+reply"
print(result["distraction"])
# "Solve your TD"
```

`history() -> list[str]`

Returns the **log of all shield actions**, including deployments and message responses

Example:

``` python
log = shield.history()

for entry in log:
    print(entry)
```

This log can be used to review how the Crush Shield managed incoming crush messages over time
