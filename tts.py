import winsound
from cartesia import Cartesia
from config import CARTESIA_API_KEY

# Initialize Cartesia client
client = Cartesia(api_key=CARTESIA_API_KEY)

# Your Cartesia Voice ID
VOICE_ID = "db6b0ed5-d5d3-463d-ae85-518a07d3c2b4"


def speak(text):
    try:
        # Generate speech
        response = client.tts.generate(
            model_id="sonic-3.5",
            transcript=text,
            voice={
                "mode": "id",
                "id": VOICE_ID
            },
            output_format={
                "container": "wav",
                "encoding": "pcm_f32le",
                "sample_rate": 44100
            }
        )

        # Save audio file
        response.write_to_file("response.wav")

        # Play audio and wait until it finishes
        winsound.PlaySound("response.wav", winsound.SND_FILENAME)

    except Exception as e:
        print(f"\n❌ TTS Error: {e}")