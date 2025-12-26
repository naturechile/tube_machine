import os

class Brain:
    def __init__(self, provider, config):
        self.provider = provider
        self.config = config

    def run_chain(self, subject):
        print(f"🔬 Researching {subject}...")
        research_prompt = self.config["prompts"]["expander"].format(subject=subject)
        research_data = self.provider.generate(research_prompt)

        script_parts = []
        
        # Pull chapters dynamically from the project config
        chapters = self.config.get("chapters", [])
        
        if not chapters:
            print("⚠️ No chapters defined in project.json! Using a fallback single-act.")
            chapters = [{"name": "Full Script", "instruction": "Write a complete narrative."}]

        print(f"✍️ Composing {len(chapters)} dynamic chapters...")
        
        for chapter in chapters:
            print(f"  > Section: {chapter['name']}")
            
            # Build a prompt that uses the specific chapter instruction
            prompt = f"""
            SUBJECT: {subject}
            RESEARCH: {research_data}
            TONE: {self.config.get('tone', 'neutral')}
            RULES: {self.config.get('additional_rules', '')}
            
            CHAPTER GOAL: {chapter['instruction']}
            
            INSTRUCTION: Write this section now. Be descriptive, avoid summaries, and ensure high word count.
            """
            
            content = self.provider.generate(prompt)
            script_parts.append(content)

        # Combine all sections
        full_draft = "\n\n... [Dramatic Pause] ...\n\n".join(script_parts)

        print("🪄 Applying final polish...")
        optimizer_prompt = self.config["prompts"]["optimizer"].format(
            draft=full_draft,
            tone=self.config.get('tone', 'neutral'),
            rules=self.config.get('additional_rules', '')
        )
        
        return self.provider.generate(optimizer_prompt)



