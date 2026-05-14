# Audio Transcription Tool

A Python tool for transcribing audio files using OpenAI's Whisper API.

## Repository

https://github.com/Shahid-Sheimi/Software-Engineer-Assessment.git

## Features

- Transcribe audio files (MP3, WAV, M4A, MP4)
- Transcribe with timestamps and segments
- Handle long audio files by splitting into chunks
- Support for verbose JSON output with language detection

## Installation

```bash
pip install -r requirements.txt
```

## Requirements

- Python 3.8+
- OpenAI API key
- FFmpeg (for audio splitting)

## Setup

1. Install FFmpeg on your system:
   - Ubuntu/Debian: `sudo apt-get install ffmpeg`
   - macOS: `brew install ffmpeg`
   - Windows: Download from https://ffmpeg.org/download.html

2. Set your OpenAI API key:
   - Copy `.env.example` to `.env`: `cp .env.example .env`
   - Edit `.env` and add your API key:
   ```
   OPENAI_API_KEY=your_api_key_here
   ```

## Usage

### Basic Transcription

```python
from transcribe import transcribe_audio

result = transcribe_audio("audio.mp3")
print(result["text"])
```

### Transcription with Timestamps

```python
from transcribe import transcribe_with_timestamps

result = transcribe_with_timestamps("audio.mp3")
print(result["language"])
print(result["duration"])
for segment in result["segments"]:
    print(f"{segment['start']}-{segment['end']}: {segment['text']}")
```

### Long Audio Transcription

For audio files longer than 30 seconds, use the chunked transcription:

```python
from transcribe import transcribe_long_audio

result = transcribe_long_audio("long_audio.mp4")
print(result["text"])
```

## Supported Formats

- `.mp3`
- `.wav`
- `.m4a`
- `.mp4`

## API

### `transcribe_audio(file_path: str) -> dict`
Transcribes audio and returns the text.

### `transcribe_with_timestamps(file_path: str) -> dict`
Transcribes audio with timestamped segments.

### `transcribe_long_audio(file_path: str) -> dict`
Transcribes long audio files by splitting into chunks.

### `split_audio(file_path: str, chunk_seconds: int, output_dir: str) -> str`
Splits audio into chunks using FFmpeg.
