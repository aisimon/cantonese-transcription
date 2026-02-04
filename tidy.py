import argparse
import os
import time
import subprocess
import sys

def main():
    parser = argparse.ArgumentParser(description="Tidy up Cantonese transcripts using Ollama.")
    parser.add_argument("input_file", help="Path to the transcript file to tidy up")
    parser.add_argument(
        "-md", "--markdown", action="store_true", help="Organize content logically using Markdown formatting"
    )
    parser.add_argument("--model", default="qwen2.5:14b", help="Ollama model to use (default: %(default)s)")

    args = parser.parse_args()

    if not os.path.exists(args.input_file):
        print(f"Error: File '{args.input_file}' not found.")
        sys.exit(1)

    # Prepare logic
    base_prompt = (
        "You are a professional editor. Convert this spoken Cantonese transcript convert from whispernet"
        "into text output using Traditional characters, and insert reasonble punctuation marks. "
        "Break the text into paragraphs and sentences where appropriate. "
        "Do not add any additional information or comments."
    )
    
    if args.markdown:
        prompt = (
            f"{base_prompt} Organize the content logically using Markdown formatting "
            "(headings, paragraphs, or lists where appropriate) to make it easy to read. "
            "Output the result in Markdown format."
        )
        suffix = "_organized.md"
        mode_desc = "Organized Markdown (-md)"
    else:
        prompt = base_prompt
        suffix = "_tidy.txt"
        mode_desc = "Simple Tidy (Default)"

    # Determine output filename
    base_name = os.path.splitext(os.path.basename(args.input_file))[0]
    output_file = f"{base_name}{suffix}"

    print(f"--- Tidying up transcript using Ollama ({args.model}) ---")
    print(f"Mode:   {mode_desc}")
    print(f"Input:  {args.input_file}")
    print(f"Output: {output_file}")

    start_time = time.time()

    try:
        # Read the input file
        with open(args.input_file, 'r', encoding='utf-8') as f:
            content = f.read()

        # Run ollama
        result = subprocess.run(
            ["ollama", "run", args.model, prompt],
            input=content,
            capture_output=True,
            text=True,
            encoding='utf-8'
        )

        if result.returncode != 0:
            print(f"Error running Ollama: {result.stderr}")
            sys.exit(1)

        # Save the result
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(result.stdout)

        duration = time.time() - start_time
        print(f"--- Completed in {duration:.2f} seconds ---")
        print(f"Tidy transcript saved to {output_file}")

    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()

