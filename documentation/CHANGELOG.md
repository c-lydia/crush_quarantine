# Changelog

## Unreleased

- Added `crush-quarantine` and `python -m crush_quarantine` terminal commands.
- Made detection predictable by default; opt into the original 1% false alarms with `chaos=True`.
- Fixed “butterflies” detection and false matches on standalone “heard” and “fall”.
- Normalized whitespace in messages.
- Kept the meter within 0–100 and made its messages report actual changes.
- Added validation for meter inputs and reply modes.
- Exposed reply and meme helpers at package level; added shield reply-mode selection.
- Replaced the ineffective negative test with regression coverage.
- Fixed installation instructions and shortened the docs.

## 0.1.0 — 2025-09-19

- Initial Crush Shield, keyword detector, distractions, memes, reality checks,
  friend-style interventions, crush meter, and demo.
