from engine.providers.gemini_provider import GeminiProvider
from engine.providers.groq_provider import GroqProvider

class ProviderFactory:
    @staticmethod
    def get_provider(provider_name):
        providers = {
            "gemini": GeminiProvider,
            "groq": GroqProvider
        }
        
        selected = providers.get(provider_name.lower())
        if not selected:
            raise ValueError(f"Unknown provider: {provider_name}. Choose 'gemini' or 'groq'.")
            
        return selected()


