import os
import subprocess
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def validate_audio_file(file_path: str):
    if not os.path.exists(file_path):
        raise FileNotFoundError("Audio file not found")

    allowed_formats = [".mp3", ".wav", ".m4a", ".mp4"]
    extension = os.path.splitext(file_path)[1].lower()

    if extension not in allowed_formats:
        raise ValueError("Unsupported audio format")

    return file_path


def transcribe_audio(file_path: str):
    validate_audio_file(file_path)

    with open(file_path, "rb") as audio_file:
        response = client.audio.transcriptions.create(
            model="gpt-4o-mini-transcribe",
            file=audio_file
        )

    return {"text": response.text}


def transcribe_with_timestamps(file_path: str):
    validate_audio_file(file_path)

    with open(file_path, "rb") as audio_file:
        response = client.audio.transcriptions.create(
            model="gpt-4o-mini-transcribe",
            file=audio_file,
            response_format="verbose_json"
        )

    segments = []
    for seg in response.segments:
        segments.append({
            "start": seg["start"],
            "end": seg["end"],
            "text": seg["text"]
        })

    return {
        "language": response.language,
        "duration": response.duration,
        "segments": segments
    }


def prepare_audio(file_path: str):
    return validate_audio_file(file_path)


def split_audio(file_path: str, chunk_seconds: int = 30, output_dir: str = "/tmp/chunks"):
    os.makedirs(output_dir, exist_ok=True)
    output_pattern = os.path.join(output_dir, "chunk_%03d.wav")

    command = [
        "ffmpeg", "-y", "-i", file_path,
        "-f", "segment", "-segment_time", str(chunk_seconds),
        "-ar", "16000", "-ac", "1", output_pattern
    ]

    subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE)

    return output_dir


def transcribe_chunks(chunk_dir: str, chunk_seconds: int = 10):
    results = []
    offset = 0
    files = sorted(os.listdir(chunk_dir))

    for file in files:
        file_path = os.path.join(chunk_dir, file)

        with open(file_path, "rb") as audio_file:
            response = client.audio.transcriptions.create(
                model="gpt-4o-mini-transcribe",
                file=audio_file,
                response_format="verbose_json"
            )

        for seg in response.segments:
            results.append({
                "start": round(seg["start"] + offset, 2),
                "end": round(seg["end"] + offset, 2),
                "text": seg["text"]
            })

        offset += chunk_seconds

    return results


def transcribe_long_audio(file_path: str):
    chunk_dir = split_audio(file_path, chunk_seconds=30)
    segments = transcribe_chunks(chunk_dir)
    full_text = " ".join([s["text"] for s in segments])

    return {
        "text": full_text,
        "segments": segments
    }