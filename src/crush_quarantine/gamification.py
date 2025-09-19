import random 

class CrushMeter:
    """Track and reduce crush level (gamified)"""
    
    def __init__(self, target: str, level: int = 100):
        self.target = target
        self.level = level
        
    def reduce(self, amount: int = None) -> str:
        if amount is None:
            amount = random.randint(5, 20)
            
        self.level = max(0, self.level - amount)
        return f"Crush level reduced by {amount}%, current: {self.level}%"
    
    def boost(self, amount: int = None) -> str:
        if amount is None:
            amount = random.randint(5, 15)
            
        self.level = min(1100, self.level + amount)
        return f"Crush level increased by {amount}%, current: {self.level}%"
    
    def status(self) -> str:
        if self.level == 0:
            return "Immunity achieved! No more crush"
        elif self.level < 30:
            return "You're in control"
        elif self.level < 70:
            return "Careful, feeling rising"
        else:
            return "Critical simp levels detected!"