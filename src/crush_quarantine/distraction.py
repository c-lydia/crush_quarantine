import random 

DISTRACTIONS = [
    "Solder your STM32 or ESP32 project",
    "Solve your TD",
    "Go for a long walk between buildings",
    "Debug some FreeRTOS configs",
    "Organize microcontroller parts",
    "Config your WiFi router",
    "Setup that firewall",
    "Cook instant noodles and reflect",
    "Learn OOP",
    "Write TP reports"
]

def generate_distraction() -> str:
    """Return a random distraction activity"""
    return random.choice(DISTRACTIONS)