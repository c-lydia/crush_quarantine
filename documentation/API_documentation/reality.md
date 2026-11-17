# Reality checks and countermeasures

All helpers return strings and can be imported from `crush_quarantine`.

| Function | Result |
| --- | --- |
| `reality_check()` | Random reality check from `REALITY_CHECKS`. |
| `disillusionment()` | Random roast from `DISILLUSIONS`. |
| `auto_reply(mode="neutral")` | Random `NEUTRAL_REPLIES` entry, a fixed lab excuse for `"busy"`, or `""` for `"ghost"`. |
| `memetic_countermeasure()` | Random multiline ASCII meme from `MEMES`. |
| `summon_friend_intervention()` | Random reminder from `INTERVENTIONS`. |

Unknown reply modes raise `ValueError`. The lists live in
`crush_quarantine.reality` and can be extended for the current process.
Nothing is sent to anyone.
