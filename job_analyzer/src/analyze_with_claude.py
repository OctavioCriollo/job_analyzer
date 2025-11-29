"""
Analyzes job offer images using Claude Code CLI (--print mode)
Uses your existing Claude Code Pro subscription - no API key needed!
"""

import os
import sys
import subprocess
from pathlib import Path
from datetime import datetime

def analyze_job_offer_with_claude(image_path):
    """Analyze a job offer image using claude --print"""

    # Get the prompt file path (relative to this script)
    script_dir = os.path.dirname(os.path.abspath(__file__))
    project_dir = os.path.dirname(script_dir)  # Parent directory (project root)
    prompt_file = os.path.join(project_dir, "docs", "image_analysis_prompt.md")

    # Verify prompt file exists
    if not os.path.exists(prompt_file):
        return f"Error: Prompt file not found at {prompt_file}"

    # Convert to absolute Windows path
    abs_path = os.path.abspath(image_path).replace('/', '\\')

    print(f"[AI] Analyzing with Claude Code CLI...")
    print(f"[INFO] Using prompt file: {prompt_file}")

    try:
        # Call claude --print with image and prompt file in ONE argument
        # Explicit labels make it clear which file is which
        combined_input = f"Analiza esta imagen: {abs_path}\n\nSiguiendo las instrucciones del siguiente prompt:\n{prompt_file}"

        result = subprocess.run(
            ['claude', '--print', '--dangerously-skip-permissions', combined_input],
            capture_output=True,
            text=True,
            timeout=300  # 5 minutes timeout
        )

        if result.returncode == 0:
            return result.stdout
        else:
            return f"Error analyzing image:\nReturn code: {result.returncode}\nSTDERR: {result.stderr}\nSTDOUT: {result.stdout}"

    except subprocess.TimeoutExpired:
        return "Error: Analysis timed out after 2 minutes"
    except Exception as e:
        return f"Error analyzing image: {str(e)}"

def save_analysis(image_path, analysis_text, output_dir):
    """Save analysis to a Markdown file"""
    image_name = Path(image_path).stem
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_file = os.path.join(output_dir, f"analysis_{image_name}_{timestamp}.md")

    # Create header
    header = f"""---
Generated: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
Source Image: {os.path.basename(image_path)}
Method: Claude Code CLI (--print mode)
---

"""

    # Save to file
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(header)
        f.write(analysis_text)

    return output_file

def main():
    if len(sys.argv) < 2:
        print("Usage: python analyze_with_claude.py <image_path>")
        sys.exit(1)

    image_path = sys.argv[1]

    # Setup paths
    script_dir = os.path.dirname(os.path.abspath(__file__))
    watch_dir = os.path.dirname(script_dir)  # Parent directory (where images are)
    output_dir = os.path.join(watch_dir, "analysis")
    os.makedirs(output_dir, exist_ok=True)

    # Analyze
    analysis = analyze_job_offer_with_claude(image_path)

    # Save
    output_file = save_analysis(image_path, analysis, output_dir)
    print(f"[SAVED] {os.path.basename(output_file)}")

if __name__ == "__main__":
    main()
