from pathlib import Path

from pydub import AudioSegment
from pydub.utils import which

from app.config import MAX_SAMPLE_SECONDS, MIN_SAMPLE_SECONDS


def _ensure_audio_backend() -> None:
    if which("ffmpeg") or which("avconv"):
        return
    raise EnvironmentError(
        "FFmpeg or avconv is required for audio conversion. Install FFmpeg and make sure it is available on PATH."
    )


def to_wav(source_path: Path, dest_path: Path) -> float:
    """Convert uploaded audio to mono 24kHz WAV. Returns duration in seconds."""
    _ensure_audio_backend()

    try:
        audio = AudioSegment.from_file(str(source_path))
    except FileNotFoundError as exc:
        raise ValueError(
            "FFmpeg/avconv is not installed or not found on PATH. Install FFmpeg and restart the app."
        ) from exc
    except Exception as exc:
        raise ValueError(
            "Audio conversion failed. Make sure FFmpeg is installed and the uploaded file is a valid audio format."
        ) from exc

    duration = len(audio) / 1000.0

    if duration < MIN_SAMPLE_SECONDS:
        raise ValueError(
            f"Audio too short ({duration:.1f}s). Provide at least {MIN_SAMPLE_SECONDS}s of clear speech."
        )
    if duration > MAX_SAMPLE_SECONDS:
        raise ValueError(
            f"Audio too long ({duration:.1f}s). Trim to under {MAX_SAMPLE_SECONDS}s for MVP."
        )

    audio = audio.set_channels(1).set_frame_rate(24000)
    dest_path.parent.mkdir(parents=True, exist_ok=True)
    audio.export(str(dest_path), format="wav")
    return duration


def wav_duration(path: Path) -> float:
    _ensure_audio_backend()
    audio = AudioSegment.from_file(str(path))
    return len(audio) / 1000.0
