import os
import requests
from recorder import record_audio
from laney_client import transcribe_audio
from config import AUDIO_PATH, CHUNK_DURATION

BACKEND_URL = os.getenv("BACKEND_URL", "http://127.0.0.1:8000")
ID_TOKEN = os.getenv("ID_TOKEN")  # optional; set if user is signed in elsewhere

def try_upload(text: str):
    """Try uploading transcript to backend; fall back to local if fails."""
    headers = {"Content-Type": "application/json"}
    if ID_TOKEN:
        headers["Authorization"] = f"Bearer {ID_TOKEN}"
    try:
        r = requests.post(f"{BACKEND_URL}/transcripts",
                          json={"text": text},
                          headers=headers,
                          timeout=10)
        if r.ok and r.json().get("saved") == "cloud":
            print("[Upload] Saved to cloud")
            return True
    except Exception as e:
        print("[Upload] Failed:", e)
    return False

def continuous_transcription() -> str:
    """Continuously record and transcribe audio until Ctrl+C."""
    full_transcript = ""
    try:
        while True:
            record_audio(str(AUDIO_PATH), duration=CHUNK_DURATION)
            text = transcribe_audio(str(AUDIO_PATH))
            full_transcript += text + " "
            print("This is the recording transcript:", text)

            # Try uploading each segment
            if not try_upload(text):
                with open("transcript_local.txt", "a", encoding="utf-8") as f:
                    f.write(text + "\n")
                print("[Save] Appended locally to transcript_local.txt")

    except KeyboardInterrupt:
        print("\n[Transcription stopped by user]")
    return full_transcript.strip()
