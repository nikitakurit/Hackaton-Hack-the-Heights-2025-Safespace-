from pathlib import Path

# Audio settings
SAMPLE_RATE = 44_100
CHUNK_DURATION = 60
AUDIO_PATH = Path("speech.wav")

# OpenAI model
TRANSCRIBE_MODEL = "gpt-5-transcribe"
