import time

class Brain:
    def __init__(self, provider, config):
        self.provider = provider
        self.config = config # This is the 'gemini_settings' or 'prompts' from JSON

    def run_chain(self, subject):
        print(f"🧠 Processing subject: {subject}")
        
        # 1. EXPANDER (Research)
        research_prompt = self.config['prompts']['expander'].format(subject=subject)
        raw_data = self.provider.generate(research_prompt)
        print("  - Expansion complete.")

        # 2. COMPOSER (Drafting)
        # We pass the research data into the next prompt
        compose_prompt = self.config['prompts']['composer'].format(
            research_data=raw_data, 
            tone=self.config['tone']
        )
        draft = self.provider.generate(compose_prompt)
        print("  - Composition complete.")

        # 3. OPTIMIZER (TTS Prep)
        optimize_prompt = self.config['prompts']['optimizer'].format(
            draft=draft, 
            rules=self.config['additional_rules']
        )
        final_script = self.provider.generate(optimize_prompt)
        print("  - Optimization complete.")

        return final_script
