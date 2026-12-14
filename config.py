
import os
from dotenv import load_dotenv

load_dotenv()

# Assistant Settings
ASSISTANT_NAME = "AURA"
LANGUAGE = "hi-IN"

# Gemini AI Settings
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
MODEL_NAME = "gemini-3.5-flash-lite"

# Voice Settings
VOICE_RATE = 125
VOICE_VOLUME = 1.0
VOICE_NAME = "zira"

# Memory Settings
MEMORY_FILE = os.path.join(
    "core",
    "voice",
    "features",
    "data",
    "memory.json"
)

# Application Settings
APP_TITLE = "AURA - Personal AI Assistant"
APP_WIDTH = 750
APP_HEIGHT = 600
