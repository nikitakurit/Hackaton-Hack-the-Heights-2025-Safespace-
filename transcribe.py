from recorder import record_audio
from laney_client import transcribe_audio
from config import AUDIO_PATH

def continuous_transcription():
    """Continuously record and transcribe audio until Ctrl+C."""
    full_transcript = ""
    try:
        while True:
            record_audio(str(AUDIO_PATH), duration=10)
            text = transcribe_audio(str(AUDIO_PATH))
            full_transcript += text + " "
            print("This is the recording transcript:", text)
    except KeyboardInterrupt:
        print("\n[Transcription stopped by user]")
    return full_transcript
