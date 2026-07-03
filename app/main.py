import os
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from app.config import CORS_ORIGINS, GENERATED_DIR, VOICES_DIR
from app.routes import tts, voices
from app.services import xtts_service

os.environ.setdefault("COQUI_TOS_AGREED", "1")


@asynccontextmanager
async def lifespan(app: FastAPI):
    VOICES_DIR.mkdir(parents=True, exist_ok=True)
    GENERATED_DIR.mkdir(parents=True, exist_ok=True)
    if os.getenv("VOICEAI_WARMUP", "false").lower() == "true":
        xtts_service.warmup()
    yield


app = FastAPI(
    title="VoiceAI Studio API",
    description="XTTS v2 voice cloning and text-to-speech backend",
    version="0.1.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[o.strip() for o in CORS_ORIGINS if o.strip()],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(voices.router)
app.include_router(tts.router)

app.mount(
    "/",
    StaticFiles(directory=str(Path(__file__).resolve().parent.parent / "voiceai-studio-html-source"), html=True),
    name="static",
)
