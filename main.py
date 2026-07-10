from services import ask_groq, speech_to_text
from speech import record_audio
from tts import speak
from utils import save_chat

# Store conversation history
messages = []

print("===================================")
print("      Welcome to AI Voice Chatbot")
print("Speak your question.")
print("Say 'exit' to quit.")
print("===================================")

while True:

    # Wait for user before recording
    input("\nPress Enter to start recording...")

    # Record user's voice
    audio_file = record_audio()

    # Convert speech to text
    user_input = speech_to_text(audio_file).strip()

    print(f"\nYou: {user_input}")

    # Skip empty recordings
    if not user_input or user_input == ".":
        print("\n⚠️ No speech detected. Please try again.")
        continue

    # Exit chatbot
    if "exit" in user_input.lower():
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

    print("\n✅ Response completed.")
    print("--------------------------------------------------")