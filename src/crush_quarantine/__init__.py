"""A totally serious system to stop catching crushes."""

from .detector import detect_crush
from .distraction import generate_distraction
from .reality import (
    reality_check,
    disillusionment,
    auto_reply,
    memetic_countermeasure,
    summon_friend_intervention,
)
from .gamification import CrushMeter
from .crush_shield import CrushShield

__all__ = [
    "detect_crush",
    "generate_distraction",
    "reality_check",
    "disillusionment",
    "auto_reply",
    "memetic_countermeasure",
    "summon_friend_intervention",
    "CrushMeter",
    "CrushShield"
]
