# backend/apis/advanced_music.py
# ROXY Agent - Advanced Music (Phase 12)

import requests
import os
from backend.ai.groq_brain import ask_jarvis
from dotenv import load_dotenv

load_dotenv("config/.env")

YOUTUBE_API_KEY = os.getenv("YOUTUBE_API_KEY")

def detect_music_mood(text):
    prompt = f"What music mood fits this: '{text}'? Reply with ONE word only: happy, sad, energetic, calm, romantic, angry, focus, party"
    mood = ask_jarvis(prompt).strip().lower()
    moods = ["happy", "sad", "energetic", "calm", "romantic", "angry", "focus", "party"]
    for m in moods:
        if m in mood:
            return m
    return "happy"

def play_mood_music(mood=None, text=None):
    try:
        if text:
            mood = detect_music_mood(text)
        mood_queries = {
            "happy":     "happy upbeat songs playlist",
            "sad":       "sad emotional songs playlist",
            "energetic": "high energy workout music",
            "calm":      "calm relaxing music playlist",
            "romantic":  "romantic love songs playlist",
            "angry":     "intense aggressive music playlist",
            "focus":     "focus study music concentration",
            "party":     "party hits dance music playlist"
        }
        query = mood_queries.get(mood, "best songs playlist")
        import webbrowser
        url = f"https://www.youtube.com/results?search_query={requests.utils.quote(query)}"
        webbrowser.open(url)
        return f"Playing {mood} music for you Sir!"
    except Exception as e:
        return f"Error: {e}"

def find_similar_songs(song_name):
    try:
        prompt = f"List 5 songs similar to '{song_name}'. Format: Artist - Song Title. One per line. No extra text."
        result = ask_jarvis(prompt)
        return f"Songs similar to {song_name}:\n{result}"
    except Exception as e:
        return f"Error: {e}"

def get_music_theory(topic):
    prompt = f"Explain this music theory concept simply: '{topic}'. Keep it under 5 lines."
    return ask_jarvis(prompt)

def find_concerts(artist, city="Jaipur"):
    try:
        prompt = f"Are there any upcoming concerts or events for '{artist}' in {city} or nearby India? Give brief info."
        return ask_jarvis(prompt)
    except Exception as e:
        return f"Error: {e}"

def get_artist_bio(artist):
    prompt = f"Give a brief biography of musician '{artist}' in 4-5 lines. Key facts only."
    return ask_jarvis(prompt)

def find_podcast(topic):
    try:
        import webbrowser
        query = f"{topic} podcast"
        url = f"https://www.youtube.com/results?search_query={requests.utils.quote(query)}"
        webbrowser.open(url)
        return f"Opening podcasts about {topic} Sir!"
    except Exception as e:
        return f"Error: {e}"

def play_radio(genre="hindi"):
    try:
        import webbrowser
        radio_stations = {
            "hindi":      "https://www.youtube.com/results?search_query=hindi+radio+live",
            "english":    "https://www.youtube.com/results?search_query=english+radio+live+stream",
            "bollywood":  "https://www.youtube.com/results?search_query=bollywood+hits+radio+live",
            "classical":  "https://www.youtube.com/results?search_query=classical+music+radio+live",
            "jazz":       "https://www.youtube.com/results?search_query=jazz+radio+live+stream",
            "lofi":       "https://www.youtube.com/results?search_query=lofi+hip+hop+radio+live",
        }
        url = radio_stations.get(genre.lower(), radio_stations["hindi"])
        webbrowser.open(url)
        return f"Opening {genre} radio Sir!"
    except Exception as e:
        return f"Error: {e}"

def get_lyrics_info(song):
    try:
        import webbrowser
        url = f"https://www.google.com/search?q={requests.utils.quote(song + ' lyrics')}"
        webbrowser.open(url)
        return f"Opening lyrics for '{song}' Sir!"
    except Exception as e:
        return f"Error: {e}"

def handle_music_command(command):
    cmd = command.lower()

    if any(p in cmd for p in ["i am feeling", "i feel", "feeling like music", "music for my mood", "play music for"]):
        return play_mood_music(text=cmd)
    elif any(p in cmd for p in ["music mood", "mood music", "play mood"]):
        mood = cmd.replace("music mood","").replace("mood music","").replace("play mood music","").replace("play mood","").strip()
        return play_mood_music(mood=mood or "happy")
    elif any(p in cmd for p in ["similar songs", "songs like", "songs similar to"]):
        song = cmd.replace("similar songs to","").replace("songs like","").replace("songs similar to","").strip()
        return find_similar_songs(song or "shape of you")
    elif any(p in cmd for p in ["music theory", "explain chord", "what is scale", "music concept"]):
        topic = cmd.replace("music theory","").replace("explain","").strip()
        return get_music_theory(topic or "chord progression")
    elif any(p in cmd for p in ["concert", "live show", "music event"]):
        artist = cmd.replace("concert for","").replace("live show","").replace("music event","").strip()
        return find_concerts(artist or "arijit singh")
    elif any(p in cmd for p in ["artist bio", "who is singer", "tell me about artist", "biography of"]):
        artist = cmd.replace("artist bio","").replace("who is singer","").replace("tell me about artist","").replace("biography of","").strip()
        return get_artist_bio(artist or "ar rahman")
    elif any(p in cmd for p in ["find podcast", "open podcast", "podcast about"]):
        topic = cmd.replace("find podcast","").replace("open podcast","").replace("podcast about","").strip()
        return find_podcast(topic or "technology")
    elif any(p in cmd for p in ["play radio", "open radio", "radio station"]):
        genre = cmd.replace("play radio","").replace("open radio","").replace("radio station","").strip()
        return play_radio(genre or "hindi")
    elif any(p in cmd for p in ["find lyrics", "show lyrics", "lyrics of", "song lyrics"]):
        song = cmd.replace("find lyrics of","").replace("show lyrics of","").replace("lyrics of","").replace("song lyrics of","").replace("find lyrics","").replace("show lyrics","").strip()
        return get_lyrics_info(song or "")

    return None