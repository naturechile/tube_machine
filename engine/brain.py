import os

class SafeDict(dict):
    """
    Prevents the script from crashing if a {variable} 
    is missing or misspelled in project.json.
    """
    def __missing__(self, key):
        return '{' + key + '}'

class Brain:
    def __init__(self, provider, config):
        self.provider = provider
        # Convert config to SafeDict so it can handle dynamic variables
        self.config = SafeDict(config)

    def run_chain(self, subject):
        # 1. Setup the context with all JSON variables + the subject
        context = self.config
        context["subject"] = subject
        
        print(f"🔬 Deep Researching {subject}...")
        
        # 2. Step 1: Research (Now handles {project_name}, {location}, etc.)
        research_prompt = self.config["prompts"]["expander"].format_map(context)
        research_data = self.provider.generate(research_prompt)
        
        # Add research to context so Chapters can use it
        context["research_data"] = research_data

        script_parts = []
        chapters = self.config.get("chapters", [])
        
        if not chapters:
            print("⚠️ No chapters defined! Using fallback.")
            chapters = [{"name": "Draft", "instruction": "Write a story about {subject}."}]

        # 3. Step 2: Dynamic Chapter Generation
        print(f"✍️ Composing {len(chapters)} chapters...")
        for chapter in chapters:
            print(f"  > Section: {chapter['name']}")
            
            # Format the instruction using ANY variable in your JSON
            instruction = chapter['instruction'].format_map(context)
            
            prompt = f"""
            PROJECT: {context.get('project_name', 'Unnamed')}
            TONE: {context.get('tone', 'atmospheric')}
            RULES: {context.get('additional_rules', '')}
            
            GOAL: {instruction}
            
            Write this section now. Do not summarize. Be wordy and descriptive.
            """
            
            content = self.provider.generate(prompt)
            script_parts.append(content)

        # 4. Final Stitch
        full_draft = "\n\n... [Dramatic Pause] ...\n\n".join(script_parts)
        context["draft"] = full_draft

        # 5. Final Step: Polish
        print("🪄 Applying final atmospheric polish...")
        optimizer_prompt = self.config["prompts"]["optimizer"].format_map(context)
        
        return self.provider.generate(optimizer_prompt)



