"""
crush_shield.py

Main system to deploy crush shield and respond to incoming messages.
"""
import time
from .detector import detect_crush
from .distraction import generate_distraction
from .reality import reality_check, disillusionment, auto_reply, memetic_countermeasure, summon_friend_intervention
from .gamification import CrushMeter

class CrushShield:
    def __init__(self, target_name: str):
        self.target = target_name
        self.activated_at = None
        self.log = []
        self.meter = CrushMeter(target_name)

    def deploy(self):
        self.activated_at = time.time()
        msg = f"[{time.ctime()}] Shield deployed for {self.target} — distractions incoming."
        self.log.append(msg)
        print(msg)

    def respond_to_message(self, incoming_text: str):
        flagged = detect_crush(incoming_text)
            
        if flagged:
            d = generate_distraction().strip()
            r = auto_reply("neutral").replace("\n", " ")
            m = memetic_countermeasure()
            reality_msg = reality_check().replace("\n", " ")
            disillusion_msg = disillusionment().replace("\n", " ")
            intervention_msg = summon_friend_intervention().replace("\n", " ")
            reduce_msg = self.meter.reduce()

            action = (
                f"Flagged crush:\n"
                f"   Distraction: {d}\n"
                f"   Reply: {r}\n"
                f"   Meme: {m}\n"
                f"   Crush level: {reduce_msg}\n"
                f"   Reality: {reality_msg}\n"
                f"   Disillusion: {disillusion_msg}\n"
                f"   Intervention: {intervention_msg}"
            )
        
            self.log.append(action)
            return {
                "action": "distract+reply",
                "distraction": d,
                "reply": r,
                "meme": m, 
                "reduce": reduce_msg,
                "reality": reality_msg,
                "disillusion": disillusion_msg,
                "intervention": intervention_msg
            }
        else:
            self.log.append("No crush detected; no action.")
            return {"action": "noop"}

    def history(self):
        return list(self.log)
