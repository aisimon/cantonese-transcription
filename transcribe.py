import mlx_whisper
import time
import argparse
import os
from pydub import AudioSegment

def main():
    parser = argparse.ArgumentParser(
        description="Transcribe audio files using MLX Whisper (optimized for Apple Silicon)."
    )
    parser.add_argument("audio_file", help="Path to the audio file to transcribe")
    parser.add_argument(
        "--model", 
        default="mlx-community/whisper-large-v3-turbo", 
        help="Model path or HuggingFace repo (default: %(default)s)"
    )
    parser.add_argument("--output", "-o", help="Path to save the transcript (default: audio_filename.txt)")
    parser.add_argument(
        "--language", 
        default="zh", 
        help="Language code (default: %(default)s, covers Cantonese/Mandarin)"
    )

    args = parser.parse_args()

    if not os.path.exists(args.audio_file):
        print(f"Error: File not found: {args.audio_file}")
        return

    # Determine output filename if not provided
    if not args.output:
        base_name = os.path.splitext(args.audio_file)[0]
        args.output = f"{base_name}.txt"

    input_file = args.audio_file
    temp_audio = None
    
    # Auto-convert webm or other video formats if needed
    ext = os.path.splitext(input_file)[1].lower()
    if ext in ['.webm', '.mp4', '.mkv', '.mov']:
        print(f"--- Converting {ext} to temporary M4A ---")
        try:
            audio = AudioSegment.from_file(input_file)
            temp_audio = f"temp_{int(time.time())}.m4a"
            audio.export(temp_audio, format="m4a")
            input_file = temp_audio
        except Exception as e:
            print(f"Warning: Conversion failed ({e}). Attempting to transcribe original file anyway.")

    try:
        print(f"--- Loading {args.model} ---")
        start_time = time.time()

        # Transcribe with optimization (fp16=True is optimized for M-series GPUs)
        result = mlx_whisper.transcribe(
            input_file, 
            path_or_hf_repo=args.model,
            language=args.language,
            fp16=True
        )

        end_time = time.time()
        print(f"--- Completed in {end_time - start_time:.2f} seconds ---")

        # Save output
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(result['text'])

        print(f"Transcript saved to {args.output}")

    finally:
        # Cleanup temporary file
        if temp_audio and os.path.exists(temp_audio):
            os.remove(temp_audio)

if __name__ == "__main__":
    main()

