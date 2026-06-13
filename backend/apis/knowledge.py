# backend/apis/knowledge.py
# Knowledge Agent - Phase 17

import requests
import webbrowser
from backend.ai.groq_brain import ask_jarvis
from dotenv import load_dotenv
import os

load_dotenv("config/.env")

NASA_API_KEY = os.getenv("NASA_API_KEY")

def get_space_events():
    try:
        url = f"https://api.nasa.gov/planetary/apod?api_key={NASA_API_KEY}"
        response = requests.get(url, timeout=10)
        data = response.json()
        title = data.get("title", "")
        explanation = data.get("explanation", "")[:200]
        return f"NASA Today — {title}:\n{explanation}... Sir!"
    except Exception as e:
        return f"Error: {e}"

def get_science_fact():
    prompt = "Give one fascinating science fact. One sentence only. Make it mind-blowing."
    return ask_jarvis(prompt)

def get_today_in_history():
    try:
        import datetime
        now = datetime.datetime.now()
        prompt = f"What important historical event happened on {now.strftime('%B %d')} in history? Give one event with year. Brief."
        return ask_jarvis(prompt)
    except Exception as e:
        return f"Error: {e}"

def get_famous_quote(topic="life"):
    prompt = f"Give one famous inspirational quote about {topic} with author name. Format: 'Quote' — Author"
    return ask_jarvis(prompt)

def get_did_you_know():
    prompt = "Give one amazing 'Did you know' fact. Start with 'Did you know that'. One sentence."
    return ask_jarvis(prompt)

def get_brain_teaser():
    prompt = "Give one tricky brain teaser with answer. Format: Question: ... Answer: ..."
    return ask_jarvis(prompt)

def get_riddle():
    prompt = "Give one clever riddle with answer. Format: Riddle: ... Answer: ..."
    return ask_jarvis(prompt)

def get_word_puzzle():
    prompt = "Give one word puzzle or wordplay challenge with answer. Keep it fun and clever."
    return ask_jarvis(prompt)

def detect_fake_news(headline):
    prompt = f"Analyze this news headline for credibility: '{headline}'. Is it likely real or fake? Give brief reasoning. Be honest."
    return ask_jarvis(prompt)

def summarize_youtube_video(url):
    try:
        prompt = f"I want to summarize this YouTube video: {url}. Based on the URL/title, what is this video likely about? Give a brief summary guess."
        webbrowser.open(url)
        return f"Opening video Sir! {ask_jarvis(prompt)}"
    except Exception as e:
        return f"Error: {e}"

def get_random_knowledge(topic):
    prompt = f"Tell me something fascinating about '{topic}' that most people don't know. 2-3 sentences max."
    return ask_jarvis(prompt)

def get_vocabulary_word():
    prompt = "Give one advanced English vocabulary word with meaning and example sentence. Format: Word: ... Meaning: ... Example: ..."
    return ask_jarvis(prompt)

def explain_concept(concept):
    prompt = f"Explain '{concept}' in simple terms like I'm 15 years old. 3-4 sentences max."
    return ask_jarvis(prompt)

def handle_knowledge_command(command):
    cmd = command.lower()

    if any(p in cmd for p in ["space event", "nasa today", "space today", "astronomy today"]):
        return get_space_events()
    elif any(p in cmd for p in ["science fact", "scientific fact", "science today"]):
        return get_science_fact()
    elif any(p in cmd for p in ["today in history", "this day in history", "historical event today"]):
        return get_today_in_history()
    elif any(p in cmd for p in ["famous quote", "quote of the day", "inspire me", "motivational quote"]):
        topic = cmd.replace("famous quote about","").replace("quote about","").replace("quote of the day","").replace("inspire me","").replace("motivational quote","").strip()
        return get_famous_quote(topic or "life")
    elif any(p in cmd for p in ["did you know", "fun fact", "interesting fact", "amazing fact"]):
        return get_did_you_know()
    elif any(p in cmd for p in ["brain teaser", "puzzle me", "give me a teaser"]):
        return get_brain_teaser()
    elif any(p in cmd for p in ["riddle", "give me a riddle", "tell me a riddle"]):
        return get_riddle()
    elif any(p in cmd for p in ["word puzzle", "wordplay", "word game"]):
        return get_word_puzzle()
    elif any(p in cmd for p in ["fake news", "is this real", "fact check", "check this news"]):
        headline = cmd.replace("fake news check","").replace("is this real","").replace("fact check","").replace("check this news","").strip()
        return detect_fake_news(headline or "breaking news headline")
    elif any(p in cmd for p in ["summarize video", "youtube summary", "summarize youtube"]):
        url = cmd.replace("summarize video","").replace("youtube summary","").replace("summarize youtube","").strip()
        return summarize_youtube_video(url or "https://youtube.com")
    elif any(p in cmd for p in ["vocabulary word", "new word", "word of the day"]):
        return get_vocabulary_word()
    elif any(p in cmd for p in ["explain", "what is", "tell me about"]):
        concept = cmd.replace("explain","").replace("what is","").replace("tell me about","").strip()
        return explain_concept(concept or "quantum physics")
    elif any(p in cmd for p in ["tell me something about", "facts about", "knowledge about"]):
        topic = cmd.replace("tell me something about","").replace("facts about","").replace("knowledge about","").strip()
        return get_random_knowledge(topic or "universe")

    return None