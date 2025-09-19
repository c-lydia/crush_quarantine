from crush_quarantine.crush_shield import CrushShield

def main():
    shield = CrushShield("Idk")
    shield.deploy()

    messages = [
        "I think I might have a crush on you...",
        "You're so cute, I can't stop thinking about you",
        "Let's study tomorrow",
        "Wow, I really like you",
        "Do you want to grab lunch?"
    ]

    for msg in messages:
        print(f"\nIncoming message: '{msg}'")
        result = shield.respond_to_message(msg)

        if result["action"] == "distract+reply":
            print("- Flagged crush:")
            print(f"   Distraction: {result['distraction']}")
            print(f"   Reply: {result['reply']}")
            print(f"   Meme: {result['meme']}")
            print(f"   Crush level: {result['reduce']}")
            print(f"   Reality: {result['reality']}")
            print(f"   Disillusion: {result['disillusion']}")
            print(f"   Intervention: {result['intervention']}\n")
        else:
            print("No action taken.")

    print("\n📜 Shield History Log:")
    for entry in shield.history():
        print(entry)
        print()  

    print("\nFinal Crush Meter Status:")
    print(shield.meter.status())

if __name__ == "__main__":
    main()
