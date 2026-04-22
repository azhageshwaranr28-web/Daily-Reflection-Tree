def ai_agent_reflection(user_input):
    user_input = user_input.lower()

    if "tired" in user_input:
        return "😴 You seem tired. Take proper rest and stay hydrated."

    elif "happy" in user_input:
        return "😊 That's great! What made you happy today?"

    elif "stress" in user_input or "sad" in user_input:
        return "💡 Try relaxation techniques like meditation or talking to a friend."

    elif "productive" in user_input:
        return "🚀 Awesome! Keep up your productive momentum!"

    else:
        return "🤔 Interesting. Reflect deeper and identify key takeaways from your day."


if __name__ == "__main__":
    print("🤖 AI Reflection Agent\n")
    user = input("Describe your day: ")
    response = ai_agent_reflection(user)

    print("\nAI Suggestion:")
    print(response)
