import os
from dotenv import load_dotenv, find_dotenv
from google import genai
from engine.base_provider import BaseProvider

load_dotenv(find_dotenv())

class GeminiProvider(BaseProvider):
    def __init__(self, model_name="gemini-2.0-flash"):
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise ValueError("GEMINI_API_KEY not found in .env")
        
        self.client = genai.Client(api_key=api_key)
        self.model_name = model_name

    def get_available_models(self):
        """Returns a list of all models that support text generation."""
        try:
            # 2025 SDK syntax to list and filter models
            models = self.client.models.list()
            # We want models that support 'generateContent'
            return [m.name.replace("models/", "") for m in models 
                    if "generateContent" in m.supported_actions]
        except Exception as e:
            print(f"⚠️ Error fetching model list: {e}")
            return []

    def check_status(self):
        """Detailed health check for the --status flag."""
        available = self.get_available_models()
        
        # If our preferred model isn't in the list, the API call will likely fail
        is_preferred_available = self.model_name in available
        
        status_report = {
            "status": "online" if available else "offline",
            "preferred_model": self.model_name,
            "preferred_available": is_preferred_available,
            "all_available": available,
            "error": None
        }

        # Try a quick ping with the preferred model
        if is_preferred_available:
            try:
                self.client.models.generate_content(model=self.model_name, contents="ping")
            except Exception as e:
                status_report["status"] = "restricted"
                status_report["error"] = str(e)
        
        return status_report

    def generate(self, prompt):
        # The core generation logic remains the same
        response = self.client.models.generate_content(
            model=self.model_name,
            contents=prompt
        )
        return response.text



