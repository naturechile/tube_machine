import os
import json
import argparse
from pathlib import Path
from engine.brain import Brain
from engine.provider_factory import ProviderFactory

def check_machine_health(provider_name):
    """Checks the connection to the specific AI provider and reports status."""
    print(f"🔍 Checking Health for Provider: {provider_name.upper()}...")
    try:
        # Get the provider from the factory
        provider = ProviderFactory.get_provider(provider_name)
        
        # Run the provider's specific check_status method
        health = provider.check_status()
        
        if health["status"] == "online":
            print(f"✅ API Connection: SUCCESS")
            
            # 1. Report available models (common to both)
            models = health.get("usable_models") or health.get("available_models") or []
            if models:
                print(f"📋 Available Models: {', '.join(models[:5])}")
            
            # 2. Provider-specific detailed reporting
            if provider_name == "gemini":
                preferred = health.get("preferred_model")
                if health.get("is_preferred_usable"):
                    print(f"🟢 Preferred Model '{preferred}' is ACTIVE.")
                else:
                    print(f"🟡 Warning: '{preferred}' is RESTRICTED (Limit 0).")
            
            elif provider_name == "groq":
                print(f"⚡ Status: Groq LPU inference is ready (High Speed).")

        else:
            print(f"❌ API Connection: OFFLINE")
            print(f"❗ Error: {health.get('error', 'Unknown Error')}")
            
    except Exception as e:
        print(f"🚨 Setup Error: {e}")

def setup_project(project_name):
    """Creates the directory structure and default config for a new project."""
    base_dir = Path("projects") / project_name
    scripts_dir = base_dir / "scripts"
    audio_dir = base_dir / "audio"
    
    os.makedirs(scripts_dir, exist_ok=True)
    os.makedirs(audio_dir, exist_ok=True)
    
    project_config = {
        "project_name": project_name,
        "tone": "spooky and atmospheric",
        "additional_rules": "Strictly spoken dialogue. No stage directions. Use ellipses (...) for dramatic pauses.",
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
        f.write("# Enter one subject per line\nRebecca Nurse\nGiles Corey\n")

    print(f"✅ Project '{project_name}' created at {base_dir}")

def process_project(project_name, provider_name):
    """Runs the AI pipeline for a specific project using the chosen provider."""
    project_path = Path("projects") / project_name
    config_path = project_path / "project.json"
    subjects_path = project_path / "list_of_subjects.txt"

    if not config_path.exists():
        print(f"❌ Error: Project '{project_name}' not found.")
        return

    with open(config_path, "r") as f:
        config = json.load(f)

    # Instantiate the requested provider via the Factory
    try:
        provider = ProviderFactory.get_provider(provider_name)
        brain = Brain(provider, config)
    except Exception as e:
        print(f"🚨 Failed to initialize {provider_name}: {e}")
        return

    # Read subjects
    with open(subjects_path, "r") as f:
        subjects = [line.strip() for line in f if line.strip() and not line.startswith("#")]

    if not subjects:
        print("⚠️ No subjects found in list_of_subjects.txt")
        return

    print(f"🧠 Processing {len(subjects)} subjects using {provider_name.upper()}...")

    for subject in subjects:
        print(f"⏳ Generating script for: {subject}...")
        final_script = brain.run_chain(subject)
        
        safe_name = subject.lower().replace(" ", "_")
        script_file = project_path / "scripts" / f"{safe_name}.txt"
        
        with open(script_file, "w") as f:
            f.write(final_script)
            
        print(f"✨ Script saved: {script_file}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Tube Machine: AI Script & Audio Generator")
    
    parser.add_argument("--new", type=str, help="Initialize a new project (name)")
    parser.add_argument("--process", type=str, help="Process an existing project (name)")
    parser.add_argument("--status", action="store_true", help="Check API provider health")
    parser.add_argument("--provider", type=str, default="groq", choices=["gemini", "groq"], 
                        help="Select the AI provider (default: groq)")

    args = parser.parse_args()

    if args.status:
        check_machine_health(args.provider)
    elif args.new:
        setup_project(args.new)
    elif args.process:
        process_project(args.process, args.provider)
    else:
        parser.print_help()



