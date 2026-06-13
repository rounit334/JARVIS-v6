import os
import sys
sys.path.append("E:/JARVIS")
from deep_translator import GoogleTranslator
from dotenv import load_dotenv

load_dotenv("config/.env")

# Language codes
LANGUAGES = {
    "hindi": "hi",
    "french": "fr",
    "spanish": "es",
    "german": "de",
    "italian": "it",
    "portuguese": "pt",
    "russian": "ru",
    "japanese": "ja",
    "chinese": "zh-CN",
    "korean": "ko",
    "arabic": "ar",
    "turkish": "tr",
    "dutch": "nl",
    "swedish": "sv",
    "greek": "el",
    "polish": "pl",
    "urdu": "ur",
    "bengali": "bn",
    "tamil": "ta",
    "telugu": "te",
    "marathi": "mr",
    "gujarati": "gu",
    "punjabi": "pa",
    "kannada": "kn",
    "malayalam": "ml",
    "english": "en",
}

def translate_text(text, target_language="hindi", source_language="auto"):
    try:
        # Get language code
        target_code = LANGUAGES.get(target_language.lower(), target_language)

        # Translate
        translator = GoogleTranslator(
            source=source_language,
            target=target_code
        )
        translated = translator.translate(text)

        return f"Translation Sir! '{text}' in {target_language} is '{translated}'!"

    except Exception as e:
        return f"Translation error Sir! {str(e)}"

def detect_and_translate(text, target_language="english"):
    try:
        target_code = LANGUAGES.get(target_language.lower(), "en")

        translator = GoogleTranslator(
            source="auto",
            target=target_code
        )
        translated = translator.translate(text)

        return f"Translated to {target_language} Sir! '{translated}'"

    except Exception as e:
        return f"Translation error Sir! {str(e)}"

def get_supported_languages():
    langs = ", ".join(LANGUAGES.keys())
    return f"I support these languages Sir! {langs}"

# Test
if __name__ == "__main__":
    print("Testing Translator...")
    print(translate_text("Hello", "hindi"))
    print(translate_text("Good morning", "french"))
    print(translate_text("How are you", "japanese"))