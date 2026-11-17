import random

REALITY_CHECKS = [
    "He probably doesn't even know what a microcontroller is",
    "Would she survive Electromagnetic? Doubtful",
    "Focus: your STM32 pinout is more reliable than them",
    "Crushes are just brain bugs, debug them",
    "Do they even close parentheses properly?"
]

DISILLUSIONS = [
    "They probably wear socks with sandals",
    "Bet they rage-quit over semicolon",
    "They might use 220 Chrome tabs only for YouTube",
    "Definitely the type to say 'I'm good at Excel' as a flex"
]

NEUTRAL_REPLIES = [
    "lol",
    "busy atm :)",
    "working on something rn",
    "let's talk later",
    "hahaha, true",
    "that's interesting",
    "wow cool"
]

MEMES = [
    r"""
      (\_/)
      ( •_•)
     / >💻   Not now, I'm coding.
    """,
    r"""
     ┏(^0^)┛     *memetic buffer engaged*
    """,
    r"""
    [SYSTEM] CRUSH SHIELD: ACTIVATED
    """
]

INTERVENTIONS = [
    "Friend Alert: Stop daydreaming, start soldering",
    "Hey! Lab reports > Love reports",
    "Remember, deadlines don't wait for crushes",
    "SYSTEM INTERRUPT: Back to studying, soldier"
]

def reality_check() -> str:
    return random.choice(REALITY_CHECKS)

def disillusionment() -> str:
    return random.choice(DISILLUSIONS)

def auto_reply(mode: str = "neutral") -> str:
    """Suggest a reply without sending anything. Ghost mode returns silence."""
    if mode == "neutral":
        return random.choice(NEUTRAL_REPLIES)
    elif mode == "busy":
        return "afk, in lab :/ (lab's duties)"
    elif mode == "ghost":
        return ""
    raise ValueError("mode must be 'neutral', 'busy', or 'ghost'")

def memetic_countermeasure() -> str:
    return random.choice(MEMES)

def summon_friend_intervention() -> str:
    return random.choice(INTERVENTIONS)
