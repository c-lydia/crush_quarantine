# reality.py

Provides **reality checks, disillusions, and interventions** to keep you focused when the Crush Meter goes critical.

---

## Constants

`REALITY_CHECKS`

A list of **brutal reality reminders** to reduce crush intensity.  

Used by `reality_check()` to generate a random output.  

Examples:

- `"He probably doesn't even know what a microcontroller is"`
- `"Would she survive Electromagnetic? Doubtful"`
- `"Crushes are just brain bugs, debug them"`

`DISILLUSIONS`

A collection of **harsh disillusionments** meant to break idealized images of a crush.

Used by `disillusionment()`.  

Examples:

- `"Bet they rage-quit over semicolon"`
- `"They might use 220 Chrome tabs only for YouTube"`
- `"Definitely the type to say 'I'm good at Excel' as a flex"`

`NEUTRAL_REPLIES`

A set of **safe, autopilot replies** that defuse emotional tension in conversations.  

Used by `auto_reply(mode="neutral")`.  

Examples:

- `"lol"`
- `"busy atm :)"`
- `"let's talk later"`
- `"hahaha, true"`

`MEMES`

A set of **ASCII-art memes** used as humorous countermeasures.  

Selected randomly by `memetic_countermeasure()`.  

Examples:

```text
  (\_/)
  ( •_•)
 / >💻   Not now, I'm coding.
```

``` text
 ┏(^0^)┛     *memetic buffer engaged*
```

``` text
[SYSTEM] CRUSH SHIELD: ACTIVATED
```

`INTERVENTIONS`

A list of **friend-style intervention messages** that act as wake-up calls.

Used by `summon_friend_intervention()`.

Examples:

- `"Friend Alert: Stop daydreaming, start soldering"`
- `"Hey! Lab reports > Love reports"`
- `"Remember, deadlines don't wait for crushed"`
- `"SYSTEM INTERRUPT: Back to studying, soldier"`

---

## Functions

`reality_check() -> str`

return: a random **reality check** line.  
Used to remind you that the crush may not be as ideal as you think.

Example:

``` python
from crush_quarantine.reality import reality_check
print(reality_check())
# "Focus: your STM32 pinout is more reliable than them"
```

`disillusionment() -> str`

return: random **disillusion** phrase to break the illusion of perfection

Example:

``` python
from crush_quarantine import disillusionment
print(disillusionment())
# "Bet they rage-quit over semicolon"
```

`auto_reply(mode: str = "neutral") -> str`

Generates and **auto-reply message**

- `mode: str = "neutral"` (default), `"busy"`, or `"ghost"`

Example:

``` python
from crush_quarantine.reality import auto_reply
print(auto_reply()) # "working on somthing rn"
print(auto_reply("busy")) # "afk, in lab :/ (lab's duties)"
print(auto_reply("ghost")) # ""
```

`memetic_countermeasure() -> str`

Deploys a **meme response** for lighthearted crush defense

Example:

``` python
from crush_quarantine.reality import memetic_countermeasure
print(memetic_countermeasure())
#  (\_/) 
#  ( •_•) 
# / >💻   Not now, I'm coding.
```

`summon_friend_intervention() -> str`

Simulates a **friend intervention** when the Crush Meter is dangerously high

Exmaple:

``` python
from crush_quarantine.reality import summon_friend_intervention
print(summon_friend_intervention())
# "Friend Alert: Stop daydreaming, start soldering"
```
