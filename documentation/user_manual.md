# Crush Quarantine - User Manual

**Version:** 0.1.0
**Author:** Chheng Lydiya

---

## Table of Contents

1. Introduction
2. Getting Started
3. Deploying your Crush Shield
4. Responding to Messages
5. Understanding the Crush Meter
6. Logs and History
7. Customization
8. Tips & Tricks

---

## Introduction

Welcome to **Crush Quarantine**, your personal anti-crush system!
This tool helps you stay focused, gamifying the process of keeping crushes from taking over your life.

the **Crush Shield** will detect crush-related messages and respond automatically with:

- Distractions
- Memes
- Reality checks
- Friend interventions

Everything is tracked in the **Crush Meter** so you know how "dangerous" your crush intensity is.

---

## Getting Started

1. Install the package:

    ``` bash
    pip install -e src
    ```

2. Verify installation:

    ``` bash
    python3 demo/demo.py
    ```

You should see messages indicating your shield is deployed.

---

## Deploying your Crush Shield

``` python
from crush_quarantine.crush_shield import CrushShield

shield = CrushShield("Idk")
shield.deploy()
```

- `deploy()` activates the shield and logs the start time
- The shield will now be ready to respond to incoming messages automatically

---

## Responding to Messages

``` python
incoming_message = "I think I might have a crush on you..."
result = shield.respond_to_message(incoming_message)
print(result)
```

- If a crush is detected, the shield will:
  - Send a distraction
  - Generate a meme
  - Reply with a neutral response
  - Optionally trigger a friend intervention
- If no crush is detected, no action is taken

### Example Output

``` yaml
- Flagged crush:
   Distraction: Cook instant noodles and reflect
   Reply: busy atm :)
   Meme: 
      (\_/)
      ( •_•)
     / >💻   Not now, I'm coding.
    
   Crush level: Crush level reduced by 10%, current: 90%
   Reality: Focus: your STM32 pinout is more reliable than them
   Disillusion: They probably wear socks with sandals
   Intervention: Hey! Lab reports > Love reports
```

---

## Understanding the Crush Meter

The **Crush Meter** tracks your crush intensity:

- 100% - Dangerously infatuated
- 75% - Careful, feeling rising
- 50% - Moderate crush
- 25% - Loe crush, focus restored
- 0% Crush fully quarantined

Use the `shield.meter.status()` method to view the current level.

---

## Logs and History

Check what the shield has done:

``` python
for entry in shield.history():
    print(entry)
```

- Each log entryu shows the actions taken for detected crushed
- Logs help you track repeated distractions or interventions

---

## Customization

You can customize:

- **Distractions:** Add your own tasks in `distraction.py`
- **Memes:** Update or expand the `MEMES` list in `reality.py`
- **Reality checks:** Modify `reality_check()` and `disillusionment()`
- **Friend interventions:** Update `summon_friend_intervention()`

---

## Tips & Tricks

- Use the shield during study sessions for maximum efficiency
- Customize distractions that you actually enjoy - soldering, coding, or music practice
- Keep the Crush Meter visible to gamify your focus
- Combine with your `demo.py` to simulate different crush scenarios
