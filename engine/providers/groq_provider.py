import os
from groq import Groq
from dotenv import load_dotenv, find_dotenv
from engine.base_provider import BaseProvider

# This line finds your .env file and loads the GROQ_API_KEY into your system memory
load_dotenv(find_dotenv())

class GroqProvider(BaseProvider):
    def __init__(self, model_name="llama-3.3-70b-versatile"):
        self.api_key = os.getenv("GROQ_API_KEY")
        if not self.api_key:
            raise ValueError("GROQ_API_KEY not found in .env")
        
        self.client = Groq(api_key=self.api_key)
        self.model_name = model_name

    def check_status(self):
        """Verifies API connection by listing models."""
        try:
            # Groq SDK syntax to list models
            models_list = self.client.models.list()
            available_ids = [m.id for m in models_list.data]
            
            return {
                "status": "online",
                "model": self.model_name,
                "available_models": available_ids[:5]
            }
        except Exception as e:
            return {
                "status": "offline",
                "error": str(e)
            }

    def generate(self, prompt):
        try:
            completion = self.client.chat.completions.create(
                model=self.model_name,
                messages=[{"role": "user", "content": prompt}]
            )
            return completion.choices[0].message.content
        except Exception as e:
            return f"Error with Groq: {str(e)}"



