"""
Lightweight monitor that detects new images and triggers analysis
Automatically activates venv, analyzes, and deactivates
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
VENV_PYTHON = os.path.join(PROJECT_DIR, "venv", "Scripts", "python.exe")
ANALYZER_SCRIPT = os.path.join(SCRIPT_DIR, "analyze_with_claude.py")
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

def analyze_image(image_path):
    """
    Analyze a single image by running analyzer in venv
    The venv activates automatically when using venv's python executable
    """
    print(f"\n[ANALYZING] {os.path.basename(image_path)}")
    print("[VENV] Activating virtual environment...")

    try:
        # Run the analyzer using venv's python (auto-activates venv)
        # No API key needed - uses Claude Code CLI!
        result = subprocess.run(
            [VENV_PYTHON, ANALYZER_SCRIPT, image_path],
            capture_output=True,
            text=True,
            cwd=WATCH_DIRECTORY,
            env=os.environ.copy()
        )

        if result.returncode == 0:
            print(result.stdout)
            print("[SUCCESS] Analysis completed!")
            print("[VENV] Virtual environment deactivated\n")
            save_processed_image(image_path)
            return True
        else:
            print(f"[ERROR] Process failed with return code {result.returncode}")
            if result.stderr:
                print(f"STDERR: {result.stderr}")
            if result.stdout:
                print(f"STDOUT: {result.stdout}")
            return False

    except Exception as e:
        print(f"[ERROR] Error running analyzer: {str(e)}")
        return False

def main():
    """Main monitoring loop"""
    print("=" * 60)
    print("Job Offer Monitor - Auto venv activation")
    print("=" * 60)
    print(f"\nMonitoring: {WATCH_DIRECTORY}")
    print(f"Check interval: {CHECK_INTERVAL} seconds")
    print(f"Python venv: {VENV_PYTHON}")
    print("\nPress Ctrl+C to stop\n")

    # Check if venv exists
    if not os.path.exists(VENV_PYTHON):
        print(f"[ERROR] Virtual environment not found at {VENV_PYTHON}")
        print("Please create it first: python -m venv venv")
        return

    try:
        while True:
            new_images = find_new_images()

            if new_images:
                print(f"\n[NEW] Found {len(new_images)} new image(s)!")

                for image_path in new_images:
                    print(f"\n{'='*60}")
                    analyze_image(image_path)
                    print(f"{'='*60}")

            time.sleep(CHECK_INTERVAL)

    except KeyboardInterrupt:
        print("\n\nMonitor stopped by user")
    except Exception as e:
        print(f"\n[ERROR] {str(e)}")

if __name__ == "__main__":
    main()
