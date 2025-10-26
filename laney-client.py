from openai import OpenAI
from config import TRANSCRIBE_MODEL

citizen = OpenAI()
laney = citizen  # keeps your "Laney" name

def transcribe_audio(file_path):
    """Send audio file to OpenAI for transcription."""
    with open(file_path, "rb") as audio_file:
        result = laney.audio.transcriptions.create(
            model=TRANSCRIBE_MODEL,
            file=audio_file
        )
    return result.text
