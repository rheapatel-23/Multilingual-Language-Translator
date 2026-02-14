from abc import ABC, abstractmethod

class BaseTranslationEngine(ABC):
    @abstractmethod
    def translate(self, text: str, source: str, target: str, **kwargs) -> str:
        """Translate text from source to target."""
        pass
