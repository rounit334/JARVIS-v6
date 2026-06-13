import webbrowser
import urllib.parse
import os
import subprocess
import requests
from dotenv import load_dotenv

load_dotenv("config/.env")

YOUTUBE_API_KEY = os.getenv("YOUTUBE_API_KEY")

def get_first_video_url(query):
    try:
        # Use YouTube Data API to get first result
        search_url = "https://www.googleapis.com/youtube/v3/search"
        params = {
            "part": "snippet",
            "q": query,
            "key": YOUTUBE_API_KEY,
            "maxResults": 1,
            "type": "video"
        }
        response = requests.get(search_url, params=params)
        data = response.json()

        if "items" in data and len(data["items"]) > 0:
            video_id = data["items"][0]["id"]["videoId"]
            video_title = data["items"][0]["snippet"]["title"]
            video_url = f"https://www.youtube.com/watch?v={video_id}"
            return video_url, video_title
        else:
            return None, None

    except Exception as e:
        print(f"YouTube API error: {str(e)}")
        return None, None

def play_on_youtube(query):
    try:
        url, title = get_first_video_url(query)
        if url:
            webbrowser.open(url)
            return f"Playing {title} on YouTube Sir!"
        else:
            # Fallback to search
            search_query = urllib.parse.quote(query)
            webbrowser.open(f"https://www.youtube.com/results?search_query={search_query}")
            return f"Searching {query} on YouTube Sir!"
    except Exception as e:
        return f"YouTube error Sir! {str(e)}"

def play_youtube_music(query):
    try:
        # Search and get first result
        url, title = get_first_video_url(query + " song")
        if url:
            webbrowser.open(url)
            return f"Playing {title} on YouTube Sir!"
        else:
            # Fallback to YouTube Music search
            search_query = urllib.parse.quote(query)
            webbrowser.open(f"https://music.youtube.com/search?q={search_query}")
            return f"Searching {query} on YouTube Music Sir!"
    except Exception as e:
        return f"YouTube Music error Sir! {str(e)}"

def search_youtube(query):
    try:
        search_query = urllib.parse.quote(query)
        webbrowser.open(f"https://www.youtube.com/results?search_query={search_query}")
        return f"Searching {query} on YouTube Sir!"
    except Exception as e:
        return f"YouTube search error Sir! {str(e)}"

def open_youtube():
    try:
        webbrowser.open("https://www.youtube.com")
        return "Opening YouTube Sir!"
    except Exception as e:
        return f"YouTube error Sir! {str(e)}"

def open_youtube_music():
    try:
        webbrowser.open("https://music.youtube.com")
        return "Opening YouTube Music Sir!"
    except Exception as e:
        return f"YouTube Music error Sir! {str(e)}"

# Test
if __name__ == "__main__":
    print("Testing YouTube Music...")
    print(play_on_youtube("Believer Imagine Dragons"))