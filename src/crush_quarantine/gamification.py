import random
from typing import Optional


class CrushMeter:
    """Track and reduce crush level (gamified)"""

    def __init__(self, target: str, level: int = 100):
        self._validate_amount(level)
        if level > 100:
            raise ValueError("level must be between 0 and 100")
        self.target = target
        self.level = level

    @staticmethod
    def _validate_amount(amount: int) -> None:
        if isinstance(amount, bool) or not isinstance(amount, int):
            raise TypeError("level and amounts must be integers")
        if amount < 0:
            raise ValueError("level and amounts cannot be negative")

    def reduce(self, amount: Optional[int] = None) -> str:
        if amount is None:
            amount = random.randint(5, 20)

        self._validate_amount(amount)
        previous = self.level
        self.level = max(0, self.level - amount)
        return f"Crush level reduced by {previous - self.level}%, current: {self.level}%"

    def boost(self, amount: Optional[int] = None) -> str:
        if amount is None:
            amount = random.randint(5, 15)

        self._validate_amount(amount)
        previous = self.level
        self.level = min(100, self.level + amount)
        return f"Crush level increased by {self.level - previous}%, current: {self.level}%"

    def status(self) -> str:
        if self.level == 0:
            return "Immunity achieved! No more crush"
        elif self.level < 30:
            return "You're in control"
        elif self.level < 70:
            return "Careful, feelings rising"
        else:
            return "Critical simp levels detected!"
