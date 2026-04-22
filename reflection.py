def daily_reflection():
    print("🌳 Daily Reflection System\n")

    productive = input("Did you have a productive day? (yes/no): ").lower()

    if productive == "yes":
        reason = input("What made it productive? (work/learning/health): ").lower()

        if reason == "work":
            print("💼 Great job! Keep maintaining your work discipline.")
        elif reason == "learning":
            print("📚 Awesome! Keep learning something new daily.")
        elif reason == "health":
            print("💪 Good! Health is wealth. Continue your routine.")
        else:
            print("👍 Nice! Keep up the good habits.")

    elif productive == "no":
        reason = input("Why was it not productive? (distraction/low energy/no plan): ").lower()

        if reason == "distraction":
            print("📵 Tip: Reduce mobile usage and focus on priorities.")
        elif reason == "low energy":
            print("😴 Tip: Improve sleep and eat healthy food.")
        elif reason == "no plan":
            print("📅 Tip: Plan your next day before going to bed.")
        else:
            print("🔍 Try to analyze your day more clearly tomorrow.")

    else:
        print("⚠️ Please enter valid input (yes/no).")

if __name__ == "__main__":
    daily_reflection()
