from services import ask_groq
from tts import speak
from utils import save_chat

# Store conversation history
messages = []

print("===================================")
print("      Welcome to AI Chatbot")
print("Type your question below.")
print("Type 'exit' to quit.")
print("===================================")

while True:

    # Get user input
    user_input = input("\nYou: ")

    # Exit chatbot
    if user_input.lower() == "exit":
        print("\nGoodbye!")
        break

    # Save user message
    messages.append(
        {
            "role": "user",
            "content": user_input
        }
    )

    # Get AI response
    ai_reply = ask_groq(messages)

    # Save AI response
    messages.append(
        {
            "role": "assistant",
            "content": ai_reply
        }
    )

    # Print AI response
    print("\nAI:")
    print(ai_reply)

    # Save chat history
    save_chat(user_input, ai_reply)

    # Speak AI response
    speak(ai_reply)