import os
import json
import argparse
from pathlib import Path
from engine.brain import Brain
from engine.providers.gemini_provider import GeminiProvider

def setup_project(project_name):
    base_dir = Path("projects") / project_name
    scripts_dir = base_dir / "scripts"
    audio_dir = base_dir / "audio"
    
    os.makedirs(scripts_dir, exist_ok=True)
    os.makedirs(audio_dir, exist_ok=True)
    
    # New generalized structure with Prompt Chaining
    project_config = {
        "project_name": project_name,
        "provider_type": "gemini",
        "tone": "spooky and atmospheric",
        "additional_rules": "Strictly spoken dialogue. No stage directions. Use ellipses (...) for heavy, dramatic pauses.",
        "prompts": {
            "expander": "Research the historical figure {subject} from the Salem Witch Trials. Provide 5 terrifying or tragic facts about their experience.",
            "composer": "Using these facts: {research_data}, write a haunting narrative script. Tone: {tone}.",
            "optimizer": "Rewrite this draft for a voice actor: {draft}. Rules: {rules}. Ensure a slow, rhythmic pace."
        },
        "tts_settings": {
            "engine": "kokoro",
            "voice": "af_bella",
            "speed": 0.8,
            "api_url": "http://localhost:8880/v1/audio/speech"
        }
    }
    
    with open(base_dir / "project.json", "w") as f:
        json.dump(project_config, f, indent=4)
        
    with open(base_dir / "list_of_subjects.txt", "w") as f:
        f.write("# Enter one subject per line\n")
        f.write("Rebecca Nurse\n")
        f.write("Giles Corey\n")

    print(f"✅ Project '{project_name}' created at {base_dir}")

def process_project(project_name):
    project_path = Path("projects") / project_name
    config_path = project_path / "project.json"
    subjects_path = project_path / "list_of_subjects.txt"

    if not config_path.exists():
        print(f"❌ Error: Project '{project_name}' not found.")
        return

    with open(config_path, "r") as f:
        config = json.load(f)

    # Initialize the Provider (easily swappable later)
    if config["provider_type"] == "gemini":
        provider = GeminiProvider()
    else:
        raise ValueError("Unsupported provider type")

    brain = Brain(provider, config)

    # Read subjects, ignoring comments and empty lines
    with open(subjects_path, "r") as f:
        subjects = [line.strip() for line in f if line.strip() and not line.startswith("#")]

    for subject in subjects:
        # 1. Generate the script using our prompt chain
        final_script = brain.run_chain(subject)
        
        # 2. Save the script to the project folder
        safe_name = subject.lower().replace(" ", "_")
        script_file = project_path / "scripts" / f"{safe_name}.txt"
        
        with open(script_file, "w") as f:
            f.write(final_script)
            
        print(f"📄 Script saved for {subject} at {script_file}")
        # Note: Audio generation (Kokoro) will be our next feature branch!

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Tube Machine: From Idea to Audio")
    parser.add_argument("--new", type=str, help="Name of the new project to initialize")
    parser.add_argument("--process", type=str, help="Name of the project to process (run AI chain)")
    
    args = parser.parse_args()
    
    if args.new:
        setup_project(args.new)
    elif args.process:
        process_project(args.process)
    else:
        parser.print_help()


