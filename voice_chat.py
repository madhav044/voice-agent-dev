from speech import record_audio
from services import speech_to_text, ask_groq

print("Speak into the microphone...")

# Record audio
audio_file = record_audio()

# Convert speech to text
text = speech_to_text(audio_file)

print("\nTranscribed Text:")
print(text)

# Send to LLM
messages = [
    {
        "role": "user",
        "content": text
    }
]

reply = ask_groq(messages)

print("\nLLM Reply:")
print(reply)