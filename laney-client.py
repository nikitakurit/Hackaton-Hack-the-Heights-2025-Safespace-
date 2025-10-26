from openai import OpenAI
from config import TRANSCRIBE_MODEL

citizen = OpenAI()
laney = citizen  # keeps your "Laney" name

def transcribe_audio(file_path: str) -> str:
    with open(file_path, "rb") as audio_file:
        r = laney.audio.transcriptions.create(model=TRANSCRIBE_MODEL, file=audio_file)
    return r.text
