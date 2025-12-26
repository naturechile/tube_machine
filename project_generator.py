import os
import json

def get_input(prompt, default="", examples=""):
    print(f"\n👉 {prompt}")
    if examples:
        print(f"   💡 Examples: {examples}")
    result = input(f"   Enter value [{default}]: ").strip()
    return result if result else default

def generate_project():
    print("\n" + "═"*60)
    print("🎬  YOUTUBE MACHINE: PROFESSIONAL SCRIPT CREATOR  🎬")
    print("═"*60)

    # --- PHASE 1: IDENTITY ---
    project_name = input("\n📁 Project Folder Name: ").strip().replace(" ", "_")
    project_dir = os.path.join("projects", project_name)
    os.makedirs(os.path.join(project_dir, "scripts"), exist_ok=True)
    os.makedirs(os.path.join(project_dir, "audio"), exist_ok=True)

    tone = get_input("Tone", "dark, gothic, and suspenseful")
    location = get_input("Setting/Location", "Salem Village")
    year = get_input("Time Period", "1692")

    # --- PHASE 2: VIRAL STRUCTURE ---
    print("\n" + "📈 --- Retention & Engagement ---")
    
    hook = get_input(
        "THE HOOK (The first 15 seconds)", 
        "A chilling scream in the dead of night.",
        "A shocking fact, a terrifying question, or an atmospheric mystery."
    )
    
    foreshadow = get_input(
        "THE FORESHADOW (The reason to stay)", 
        "A secret hidden in a box for 300 years.",
        "A plot twist, a later tragedy, or a 'mystery' that gets solved at the end."
    )

    cta_instruction = get_input(
        "CTA STRATEGY", 
        "Ask the viewer if they believe in ghosts after the first tragedy.",
        "Ask for a subscribe, ask a question for the comments, or tell them to check the links."
    )

    # --- PHASE 3: THE BRAIN (PROMPTS) ---
    print("\n" + "🧠 --- Brain Configuration ---")
    
    expander = get_input("Research Logic", "Find deep, tragic, and rare historical facts about {subject}.")
    

   composer = f"""Act as a dark, gothic storyteller for a cinematic documentary. 
    
    CRITICAL RULES:
    1. NEVER say 'Welcome to our channel' or 'Today we are going to explore.' 
    2. Start IMMEDIATELY with the Hook: '{hook}'.
    3. Use the Foreshadowing hint early: '{foreshadow}'.
    4. NO stage directions like '**Intro Music**' or '**Opening Credits**'.
    5. ONLY write the words to be spoken.
    6. Use '(Pause for 3 seconds)' or '...' to indicate dramatic timing.
    7. The tone is {tone}. No cheerful or 'corporate' energy."""

    # --- PHASE 4: CHAPTERS ---
    print("\n" + "📚 --- Chapter Construction ---")
    chapters = []
    while True:
        name = input(f"\nChapter {len(chapters)+1} Name: ")
        instr = input(f"   Instruction (Use {{subject}}, {{location}}, etc.): ")
        chapters.append({"name": name, "instruction": instr})
        
        if input("\nAdd another chapter? (y/n): ").lower() != 'y':
            break

    # --- PHASE 5: SAVE CONFIG ---
    config = {
        "project_name": project_name,
        "tone": tone,
        "location": location,
        "year": year,
        "hook_strategy": hook,
        "foreshadowing": foreshadow,
        "cta": cta_instruction,
        "prompts": {
            "expander": expander,
            "composer": composer,
            "optimizer": "Review {draft}. Ensure it flows like a YouTube video. Add pauses and ensure the word count is high."
        },
        "chapters": chapters,
        "media": {
            "voice": "default",
            "music_vibe": "dark_ambient"
        }
    }

    with open(os.path.join(project_dir, "project.json"), "w") as f:
        json.dump(config, f, indent=4)

    with open(os.path.join(project_dir, "list_of_subjects.txt"), "w") as f:
        f.write("# Enter subjects here\n")

    print(f"\n" + "⭐"*30)
    print(f"SUCCESS! '{project_name}' is ready for production.")
    print(f"Next Steps:")
    print(f"1. Add names to {project_dir}/list_of_subjects.txt")
    print(f"2. Run: python main.py --process \"{project_name}\" --provider groq")
    print(f"⭐"*30 + "\n")

if __name__ == "__main__":
    generate_project()
