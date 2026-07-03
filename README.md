# VoiceAI Studio Demo

ElevenLabs-style voice cloning SaaS demo App using Coqui XTTS v2.

## What it is

A local demo app that lets you upload a short voice sample, clone the voice, and generate new speech in the cloned voice.

The App has a FastAPI backend, running XTTS V2 model to clone on a voice and generate new audio in the selected language. The backend is connected to a simple html page.

## Features

- Upload MP3/WAV voice samples
- Convert uploads to validated WAV format
- Clone a voice using XTTS v2 conditioning
- Generate speech from text
- Download generated WAV audio files

## Local testing

1. Open PowerShell in the project root.
2. Run `./install.ps1`.
3. Run `./run-server.ps1`.
4. Open `http://localhost:8000` in your browser.

OR

1. python -m venv .venv (Use python 3.12)
2. .\.venv\Scripts\Activate.ps1
3. python -m pip install --upgrade pip
4. python -m pip install -r requirements.txt
5. python -m pip install "torch>=2.8,<2.9" "torchaudio>=2.8,<2.9"
6. python -m uvicorn app.main:app --host 0.0.0.0 --port 8000
7. winget install Gyan.FFmpeg (In powershell if u don't have it already)
8. Open `http://localhost:8000` in your browser.

## Notes

- Requires Python 3.11+ and FFmpeg for audio conversion.
- The first request may take longer while XTTS v2 download & loads.
- Use `./fix-deps.ps1` if dependency issues need repair.
