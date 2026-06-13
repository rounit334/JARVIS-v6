import requests
import os
import sys
sys.path.append("E:/JARVIS")
from backend.ai.groq_brain import ask_jarvis
from dotenv import load_dotenv

load_dotenv("config/.env")

def get_cricket_score():
    try:
        # Using cricapi free tier
        url = "https://api.cricapi.com/v1/currentMatches?apikey=demo&offset=0"
        response = requests.get(url, timeout=5)
        data = response.json()

        if data.get("status") != "success":
            # Fallback to AI
            return ask_jarvis("What are the latest cricket scores today? Give brief update!")

        matches = data.get("data", [])
        if not matches:
            return "No live cricket matches right now Sir!"

        result = "Live cricket scores Sir! "
        for match in matches[:3]:
            name = match.get("name", "Unknown match")
            status = match.get("status", "")
            result += f"{name}: {status}. "

        return result

    except Exception as e:
        return ask_jarvis("What are the latest cricket scores today? Give brief update!")

def get_ipl_score():
    try:
        return ask_jarvis("What are the latest IPL 2026 scores and standings? Give brief update!")
    except Exception as e:
        return f"IPL score error Sir! {str(e)}"

def get_football_score():
    try:
        return ask_jarvis("What are the latest football scores today? Give brief update!")
    except Exception as e:
        return f"Football score error Sir! {str(e)}"

def get_sports_news():
    try:
        from backend.apis.news import get_sports_news as fetch_sports_news
        return fetch_sports_news()
    except Exception as e:
        return f"Sports news error Sir! {str(e)}"

def get_match_schedule():
    try:
        return ask_jarvis("What are the upcoming cricket matches this week? Give brief schedule!")
    except Exception as e:
        return f"Schedule error Sir! {str(e)}"

# Test
if __name__ == "__main__":
    print("Testing Sports...")
    print(get_cricket_score())
    print(get_ipl_score())