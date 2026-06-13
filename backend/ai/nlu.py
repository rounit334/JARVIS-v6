import os
import sys
sys.path.append("E:/JARVIS")
from backend.ai.groq_brain import ask_jarvis
from dotenv import load_dotenv

load_dotenv("config/.env")

# Intent patterns
INTENTS = {
    "weather": [
        "hot outside", "cold outside", "raining",
        "umbrella", "what's it like outside",
        "should i go out", "weather today",
        "temperature outside", "sunny today"
    ],
    "time": [
        "what's the time", "how late is it",
        "what hour is it", "current time"
    ],
    "news": [
        "what's happening", "any news",
        "whats going on", "latest updates",
        "anything new today"
    ],
    "music": [
        "i want to listen", "play something",
        "put on some music", "i feel like music",
        "play a song for me"
    ],
    "joke": [
        "make me smile", "cheer me up",
        "say something funny", "i need a laugh"
    ],
    "reminder": [
        "don't let me forget", "remind me later",
        "i need to remember", "set an alarm"
    ],
    "search": [
        "look up", "find out about",
        "i want to know about", "tell me about"
    ]
}

def detect_intent(command):
    try:
        command_lower = command.lower()

        # Check each intent
        for intent, patterns in INTENTS.items():
            for pattern in patterns:
                if pattern in command_lower:
                    return intent

        # Use AI for complex intents
        prompt = f"""Classify this command into one of these categories:
        weather, time, news, music, joke, reminder, search, general
        Command: {command}
        Reply with just the category name, nothing else."""

        intent = ask_jarvis(prompt).strip().lower()

        # Clean up response
        valid_intents = ["weather", "time", "news", "music",
                        "joke", "reminder", "search", "general"]
        for valid in valid_intents:
            if valid in intent:
                return valid

        return "general"

    except Exception as e:
        return "general"

def understand_command(command):
    try:
        intent = detect_intent(command)

        intent_responses = {
            "weather": "weather",
            "time": "what is the time",
            "news": "tell me the news",
            "music": "play music",
            "joke": "tell me a joke",
            "reminder": "set reminder",
            "search": f"search for {command}",
            "general": command
        }

        understood = intent_responses.get(intent, command)
        return understood, intent

    except Exception as e:
        return command, "general"

# Test
if __name__ == "__main__":
    print("Testing NLU...")
    print(detect_intent("Hey is it hot outside?"))
    print(detect_intent("Make me smile JARVIS"))
    print(detect_intent("I want to listen to something"))
    print(detect_intent("Don't let me forget to call mom"))