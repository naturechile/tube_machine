import os
import json
import argparse
from pathlib import Path

def setup_project(project_name):
    # Define paths
    base_dir = Path("projects") / project_name
    scripts_dir = base_dir / "scripts"
    audio_dir = base_dir / "audio"
    
    # Create folders
    os.makedirs(scripts_dir, exist_ok=True)
    os.makedirs(audio_dir, exist_ok=True)
    
    # Default project settings
    project_config = {
        "project_name": project_name,
        "gemini_settings": {
            "model": "gemini-1.5-flash",
            "tone": "spooky",
            "base_prompt": "Write a compelling script about the subject provided.",
            "additional_rules": "Strictly spoken dialogue. No stage directions. Use ellipses (...) for heavy, dramatic pauses."
        },
        "tts_settings": {
            "engine": "kokoro",
            "voice": "am_echo",
            "speed": 0.8,
            "api_url": "http://localhost:8880/v1/audio/speech"
        }
    }
    
    # Write project.json
    with open(base_dir / "project.json", "w") as f:
        json.dump(project_config, f, indent=4)
        
    # Write list_of_subjects.txt
    with open(base_dir / "list_of_subjects.txt", "w") as f:
        f.write("# Enter one subject per line\n")
        f.write("Example Subject 1\n")
        f.write("Example Subject 2\n")

    print(f"✅ Project '{project_name}' created successfully at {base_dir}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Tube Machine: From Idea to Audio")
    parser.add_argument("--new", type=str, help="Name of the new project to initialize")
    
    args = parser.parse_args()
    
    if args.new:
        setup_project(args.new)
    else:
        parser.print_help()
