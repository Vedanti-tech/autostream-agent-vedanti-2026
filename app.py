from intent import detect_intent
from rag import get_pricing_info
from tools import mock_lead_capture

memory = {
    "name": None,
    "email": None,
    "platform": None,
    "high_intent": False
}

def chat():
    print("AutoStream Agent Started (type 'exit' to quit)")

    while True:
        user_input = input("You: ")

        if user_input.lower() == "exit":
            break

        intent = detect_intent(user_input)

        if intent == "greeting":
            print("Agent: Hi! How can I help you with AutoStream?")

        elif intent == "pricing":
            pricing = get_pricing_info()
            print("Agent: Here are our plans:")
            print(pricing)

        elif intent == "high_intent":
            memory["high_intent"] = True
            print("Agent: Great! What's your name?")

        elif memory["high_intent"]:
            if not memory["name"]:
                memory["name"] = user_input
                print("Agent: Enter your email:")

            elif not memory["email"]:
                memory["email"] = user_input
                print("Agent: Which platform?")

            elif not memory["platform"]:
                memory["platform"] = user_input
                mock_lead_capture(
                    memory["name"],
                    memory["email"],
                    memory["platform"]
                )
                print("Agent: Done! We’ll contact you.")

        else:
            print("Agent: I didn’t understand that.")

if __name__ == "__main__":
    chat()