import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Groq API Key
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# Cartesia API Key
CARTESIA_API_KEY = os.getenv("CARTESIA_API_KEY")

# LLM Model
LLM_MODEL = "llama-3.3-70b-versatile"