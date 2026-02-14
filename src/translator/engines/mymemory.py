import requests
from .base import BaseTranslationEngine

class MyMemoryEngine(BaseTranslationEngine):
    """Translation engine using the MyMemory API (api.mymemory.translated.net)."""
    
    BASE_URL = "https://api.mymemory.translated.net/get"

    def translate(self, text: str, source: str, target: str, **kwargs) -> str:
        # MyMemory uses 'langpair' parameter like 'en|es'
        # Autodetection is supported via 'autodetect|target'
        if source == "auto":
            langpair = f"autodetect|{target}"
        else:
            langpair = f"{source}|{target}"
        
        params = {
            "q": text,
            "langpair": langpair,
            "de": kwargs.get("email", "guess@example.com") # Optional email for higher rate limits
        }
        
        timeout = kwargs.get("timeout", 10)
        
        resp = requests.get(self.BASE_URL, params=params, timeout=timeout)
        resp.raise_for_status()
        
        data = resp.json()
        
        # Structure: {"responseData": {"translatedText": "..."}, ...}
        if "responseData" in data and "translatedText" in data["responseData"]:
            return data["responseData"]["translatedText"]
            
        raise ValueError(f"MyMemory API error: {data.get('responseDetails', 'Unknown error')}")
