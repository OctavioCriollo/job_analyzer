"""
Interactive monitor - opens Claude Code session when new image is detected
"""

import os
import sys
import time
import json
import subprocess
from pathlib import Path

# Configuration
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_DIR = os.path.dirname(SCRIPT_DIR)  # Parent directory (project root)
# Accept directory as command line argument, otherwise use parent directory
WATCH_DIRECTORY = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(PROJECT_DIR)
PROCESSED_LOG = os.path.join(PROJECT_DIR, "data", "processed_images.json")
CHECK_INTERVAL = 5  # seconds

def load_processed_images():
    """Load the list of already processed images"""
    if os.path.exists(PROCESSED_LOG):
        with open(PROCESSED_LOG, 'r') as f:
            return json.load(f)
    return []

def save_processed_image(image_path):
    """Save an image as processed"""
    processed = load_processed_images()
    if image_path not in processed:
        processed.append(image_path)
        with open(PROCESSED_LOG, 'w') as f:
            json.dump(processed, f, indent=2)

def find_new_images():
    """Find images that haven't been processed yet"""
    processed = load_processed_images()
    image_extensions = ['.jpg', '.jpeg', '.png', '.gif', '.webp']

    new_images = []
    for file in os.listdir(WATCH_DIRECTORY):
        file_path = os.path.join(WATCH_DIRECTORY, file)
        if os.path.isfile(file_path):
            ext = Path(file).suffix.lower()
            if ext in image_extensions and file_path not in processed:
                new_images.append(file_path)

    return new_images

def open_claude_interactive(image_path):
    """Open an interactive Claude Code session with the image"""
    print(f"\n[NEW IMAGE] {os.path.basename(image_path)}")
    print("[ACTION] Opening interactive Claude Code session...")

    # Convert to absolute Windows path
    abs_path = os.path.abspath(image_path).replace('/', '\\')

    try:
        # Open mintty with Claude Code in interactive mode
        # Pass the image and initial prompt in Markdown format
        # Define the permanent prompt file path
        prompt_file = os.path.join(PROJECT_DIR, "docs", "image_analysis_prompt.md")

        # Verify that the prompt file exists
        if not os.path.exists(prompt_file):
            print(f"[ERROR] El archivo de prompt no existe: {prompt_file}")
            print("[ERROR] Crea el archivo image_analysis_prompt.md en el directorio job_analyzer/")
            return False

        print(f"\n[INFO] Usando prompt del archivo: {prompt_file}")

        # Pass everything in ONE argument with explicit labels
        # Makes it crystal clear which file is the image and which is the prompt
        full_command = f'claude "Analiza esta imagen: {abs_path}\n\nSiguiendo las instrucciones del siguiente prompt:\n{prompt_file}"; exec bash'

        subprocess.Popen(
            ['mintty', '-e', 'bash', '-c', full_command],
            cwd=WATCH_DIRECTORY
        )

        print("[SUCCESS] Claude Code session opened in new window")
        print("[INFO] You can now interact with Claude about this image")
        print("[INFO] When done, close the window or start a new conversation")

        # Mark as processed
        save_processed_image(image_path)
        return True

    except Exception as e:
        print(f"[ERROR] Failed to open Claude session: {str(e)}")
        return False

def main():
    """Main monitoring loop"""
    print("=" * 60)
    print("Interactive Job Offer Monitor")
    print("=" * 60)
    print(f"\nMonitoring: {WATCH_DIRECTORY}")
    print(f"Check interval: {CHECK_INTERVAL} seconds")
    print("\nWhen a new image is detected:")
    print("  - A new Claude Code window will open")
    print("  - The image will be loaded automatically")
    print("  - You can interact with Claude to analyze it")
    print("\nPress Ctrl+C to stop\n")

    try:
        while True:
            new_images = find_new_images()

            if new_images:
                print(f"\n[DETECTED] Found {len(new_images)} new image(s)!")

                for image_path in new_images:
                    print(f"\n{'='*60}")
                    open_claude_interactive(image_path)
                    print(f"{'='*60}")
                    # Small delay between opening multiple windows
                    if len(new_images) > 1:
                        time.sleep(2)

            time.sleep(CHECK_INTERVAL)

    except KeyboardInterrupt:
        print("\n\nMonitor stopped by user")
    except Exception as e:
        print(f"\n[ERROR] {str(e)}")

if __name__ == "__main__":
    main()
