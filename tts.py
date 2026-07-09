import asyncio
import edge_tts
import os

VOICE = "en-US-AriaNeural"


async def text_to_speech(text):

    communicate = edge_tts.Communicate(
        text=text,
        voice=VOICE
    )

    await communicate.save("response.mp3")


def speak(text):

    asyncio.run(text_to_speech(text))

    os.system("start response.mp3")