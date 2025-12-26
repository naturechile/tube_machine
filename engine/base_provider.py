from abc import ABC, abstractmethod

class BaseProvider(ABC):
    @abstractmethod
    def generate(self, prompt: str, system_instruction: str = None) -> str:
        """Takes a prompt and returns the generated text."""
        pass
