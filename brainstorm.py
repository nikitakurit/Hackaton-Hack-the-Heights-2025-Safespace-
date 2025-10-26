from openai import OpenAI 
import sounddevice as sd # it records audio from your microphone.
from scipy.io.wavfile import write #it saves the recording audio as a wav file
import numpy as np # it is going to combine and process the audio data
import pathlib # it help with file paths

sample_rate = 44_100
chunk_duration = 60
all_audio = []
citizen = OpenAI() 
laney = citizen # keep Laney without duplication of the Clients

# make it into a FUNCTION
def record_audio(filename, duration=10, sample_rate=44100):
    frames = int(duration * sample_rate)
    individual_chunk = sd.rec(frames, samplerate=sample_rate, channels=1, dtype='int16')
    sd.wait()
    write(filename, sample_rate, individual_chunk) # use.scipy.io.wavfile.write

full_transcript = ""

while True:
    record_audio("speech.wav",duration=10)
    with open("speech.wav","rb") as audio_file:
        result = laney.audio.transcriptions.create(
            model="gpt-5-transcribe",
            file=audio_file)
    text = result.text
    full_transcript += text + " "
    print("This is the recording transcript: ", text )
print(full_transcript)

try: #it starts the block that can catch errors and stops the program.
    while True:
        record_audio("speech.wav", duration=10)
        with open("speech.wav", "rb") as audio_file:
            result = laney.audio.transcriptions.create(
                model="gpt-5-transcribe",
                file=audio_file)
        text = result.text
        full_transcript += text + " "
        print("This is the recording transcript: ", text)
except KeyboardInterrupt:
    pass

print(full_transcript)
#now u combine all the chunks
if all_audio: # checks that its not empty and was recorded
    full_audio = np.concatenate(all_audio,axis=0) # joins it as one continious audio clip 
    write("speech.wav", sample_rate,full_audio) # saves it as a WAV file
else:
    print()

'''openai.api_key = ""''' # never made an AI model before.. I commented this part, because it brakes the code without an API key

'''laney_chatbot = OpenAI() # got this part online. but basically it makes the chatbot for the future
response = laney.responses.create(model = "gpt-5",)
from openai import OpenAI
client = OpenAI()''' # those are duplicates lines to our girl Laney

'''
stream = client.responses.create(
    model="gpt-5",
    input=[
        {
            "role": "user",
            "content": "Say 'double bubble bath' ten times fast.",
        },
    ],
    stream=True,
)

for event in stream:
    print(event)
'''

title = "Safe Space"
title = title.title()
print(title)
def safe_space():
    print("Safe Space is an app incorporated with AI to safely educate citizens about\ntheir rights throughout a routine traffic stop.\nIf a law has been violated, Laney the chatbot will warn you on your following steps.")


safe_space()

target = input("What language do you choose: ")
target = target.lower()

def language(target):
    language_list = ["french","english","spanish","russian","hindi","arabic","portuguese","chinese","japanese","korean"]
    target = (target or "").lower()
    for lang in language_list:
        if language in target():
            translated = openai.ChatCompletion.create()
            return translated.text
    return None        


if answe.startswith("Guest"):
    print(guest_authentication(answer))

def guest_authentication(answer):
    print("Reminder: You will not be able to save the history of this recording as a guest")
    option = input("At the end you can recieve the file via phone call. Would you want to do that? ")
    if option.lower() == "yes":
        phone_number = input("Enter your phone number: ")
        phone = phone_number.split("-")
    else:
        print("")
    
if answer == "Guest":
    print(guest_authentication(answer))

def history(full_transcript):
    return full_transcript

from pathlib import Path
WAV_PATH = Path("speech.wav")
# then use WAV_PATH instead of the raw string
