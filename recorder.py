import sounddevice as sd
from scipy.io.wavfile import write
from config import SAMPLE_RATE

def record_audio(filename: str, duration: int = 10, sample_rate: int = SAMPLE_RATE):
    """Record audio from the microphone and save as a WAV file."""
    frames = int(duration * sample_rate)
    audio_data = sd.rec(frames, samplerate=sample_rate, channels=1, dtype="int16")
    sd.wait()
    write(filename, sample_rate, audio_data)
    print(f"[Recorder] Saved {filename}")
