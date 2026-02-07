# Cantonese Transcription and Editing

A tool to transcribe audio files (including `.webm` video/audio) using MLX Whisper, optimized for Apple Silicon, and tidy up the transcript using Ollama.

## Setup

1. **Environment**: Recommended to use a virtual environment.
   ```bash
   python3 -m venv whisper_env
   source whisper_env/bin/activate
   pip install mlx-whisper pydub
   ```

2. **System Dependencies**: Ensure `ffmpeg` is installed (required for `pydub` and audio decoding).
   ```bash
   brew install ffmpeg
   ```

3. **Ollama**: For the "tidy up" step, ensure [Ollama](https://ollama.com/) is installed and the model is pulled:
   ```bash
   ollama pull qwen2.5:14b
   ```

## Usage

### 1. Transcribe - transcribe.py
Run the script with the path to your audio or video file:
```bash
./whisper_env/bin/python transcribe.py path/to/your/audio_or_video.webm
```
- It automatically handles `.webm`, `.mp4`, `.mkv`, and `.mov` by converting them to temporary WAV files using `pydub`.
- Default model: `mlx-community/whisper-large-v3-turbo`.
- Default language: `zh` (Cantonese/Mandarin).

### 2. Tidy Up - tidy.py
You can use the provided `tidy.py` script to convert the spoken Cantonese transcript into Standard Written Chinese using Traditional characters via Ollama.

**Default (Simple Conversion):**
```bash
python3 tidy.py path/to/transcript.txt
```
- Converts spoken Cantonese to Standard Written Chinese.
- Saves to current directory as `filename_tidy.txt`.

**Organized Markdown (-md):**
```bash
python3 tidy.py -md path/to/transcript.txt
```
- Converts spoken Cantonese to Standard Written Chinese **and** organizes it logically with Markdown (headings, lists, etc.).
- Saves to current directory as `filename_organized.md`.
