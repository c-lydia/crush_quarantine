# Crush Quarantine 🛡️

Catching feelings? Have you tried catching compiler errors instead?

A tiny Python meme package that turns crush-related messages into distractions,
reply suggestions, ASCII memes, and reality checks. Zero runtime dependencies.
Everything runs locally: it generates text, never sends messages or contacts friends.

## Install

Requires Python 3.7+. From the project folder, preferably in a virtual environment:

```bash
python -m pip install -e .
```

## Deploy the shield

```python
from crush_quarantine import CrushShield

shield = CrushShield("Lab partner")
shield.deploy()

result = shield.respond_to_message("I think I like you")
print(result["distraction"])  # e.g. Cook instant noodles and reflect
print(result["reply"])        # e.g. working on something rn
print(shield.meter.status())  # Critical simp levels detected!

shield.respond_to_message("Let's debug the STM32")  # {"action": "noop"}
```

A flagged response includes `action`, `distraction`, `reply`, `meme`, `reduce`,
`reality`, `disillusion`, and `intervention`. The meter starts at 100%;
each flagged message reduces it by 5–20 points, down to zero.
Use `shield.history()` for a copy of the session log.

## Emergency terminal mode

```bash
crush-quarantine --target "Lab partner" "You're so cute"
python -m crush_quarantine --reply-mode busy "I like you"
python demo/demo.py
```

Each terminal run starts a fresh shield. The demo processes several messages.

## Optional chaos

```python
shield = CrushShield("You Know Who", chaos=True, reply_mode="ghost")
```

- `chaos=True`: adds the original 1% random false-alarm chance. Default: off.
- `reply_mode`: `"neutral"` (random reply), `"busy"` (lab excuse), or `"ghost"` (empty string).
- Terminal equivalents: `--chaos` and `--reply-mode ghost`.

Detection is a keyword joke, not sentiment analysis. Even “I love this compiler”
triggers it. `deploy()` prints an announcement; call `respond_to_message()` yourself
for each message.

## Development

```bash
python -m unittest discover -s test -v
```

[Small API guide](documentation/user_manual.md) · [Changelog](documentation/CHANGELOG.md) · [MIT license](LICENSE.txt)

Guaranteed to fix absolutely none of your romantic problems.
