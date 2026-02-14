from .engines import MyMemoryEngine

ENGINES = {
    "mymemory": MyMemoryEngine()
}

def translate_text(text: str, source: str = "auto", target: str = "en", engine: str = "mymemory", **kwargs) -> str:
    """Translate `text` using the specified `engine`.
    """
    if engine not in ENGINES:
        raise ValueError(f"Unknown engine: {engine}")
    
    translator = ENGINES[engine]
    
    # Allow overriding api_url for libre engine
    if engine == "libre" and "api_url" in kwargs:
        translator = LibreTranslateEngine(kwargs["api_url"])
        
    return translator.translate(text, source, target, **kwargs)
