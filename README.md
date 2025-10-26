# Safe Space

> Built at **Hack the Heights 2025 (Theme: Horizons – AI in Modern Life)**  
> A 24-hour project exploring AI support for citizens during traffic stops.

## Overview
**Safe Space** is a minimal AI assistant that listens during a traffic stop, transcribes speech locally, and provides calm, law-based guidance on your rights.  
Users can run it entirely offline or log in via Google to sync data through Firebase.

## Features
- Real-time microphone recording and transcription (OpenAI API)  
- Optional Firebase Auth and Firestore sync  
- Guest mode — full functionality, no login required  
- Simple web frontend + CLI backend

## Tech Stack
- **Python** – OpenAI, FastAPI, SoundDevice, SciPy, NumPy  
- **Firebase** – Auth, Firestore, Storage  
- **Frontend** – HTML + JS + Firebase SDK  

## Setup
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
export OPENAI_API_KEY="sk-..."
export GOOGLE_APPLICATION_CREDENTIALS="/path/to/firebase.json"
python main.py
