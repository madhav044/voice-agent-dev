from groq import Groq
from config import GROQ_API_KEY, LLM_MODEL

client = Groq(api_key=GROQ_API_KEY)


def ask_groq(messages):
    response = client.chat.completions.create(
        model=LLM_MODEL,
        messages=messages
    )

    return response.choices[0].message.content


def speech_to_text(audio_file):
    with open(audio_file, "rb") as file:
        transcription = client.audio.transcriptions.create(
            file=file,
            model="whisper-large-v3"
        )

    return transcription.text