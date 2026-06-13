# backend/apis/gaming.py
# Gaming Advanced - Phase 21

import webbrowser
import requests
from backend.ai.groq_brain import ask_jarvis

def find_walkthrough(game):
    # Opens YouTube walkthrough for given game
    try:
        query = requests.utils.quote(f"{game} walkthrough guide 2024")
        webbrowser.open(f"https://www.youtube.com/results?search_query={query}")
        return f"Opening walkthrough for '{game}' Sir!"
    except Exception as e:
        return f"Error: {e}"

def find_cheat_codes(game, platform="PC"):
    # Searches cheat codes for given game and platform
    try:
        query = requests.utils.quote(f"{game} {platform} cheat codes")
        webbrowser.open(f"https://www.google.com/search?q={query}")
        return f"Searching cheat codes for '{game}' on {platform} Sir!"
    except Exception as e:
        return f"Error: {e}"

def optimize_gaming_setup():
    # Suggests gaming optimizations for Rounit's AMD Ryzen 3 5300U laptop
    prompt = """Give gaming optimization tips for AMD Ryzen 3 5300U with 8GB RAM integrated graphics laptop.
    Include: Windows settings, power plan, background apps, GPU settings. 6-8 practical tips. Brief."""
    return ask_jarvis(prompt)

def boost_fps(game="general"):
    # Gives FPS boost tips specific to AMD integrated graphics
    prompt = f"How to boost FPS for {game} on AMD Ryzen 3 with integrated Radeon graphics 8GB RAM laptop? Give 5 practical tips. Brief."
    return ask_jarvis(prompt)

def get_gaming_news():
    # Opens latest gaming news on IGN
    try:
        webbrowser.open("https://www.ign.com/news")
        return "Opening latest gaming news Sir!"
    except Exception as e:
        return f"Error: {e}"

def get_esports_scores():
    # Opens live esports scores and tournament standings
    try:
        webbrowser.open("https://www.hltv.org/results")
        webbrowser.open("https://liquipedia.net/")
        return "Opening esports scores and tournaments Sir!"
    except Exception as e:
        return f"Error: {e}"

def get_steam_recommendations(genre="action"):
    # Recommends Steam games based on genre preference
    prompt = f"Recommend 5 best {genre} games on Steam under ₹500 or free to play. Include brief reason for each. Format: Game — Reason"
    return ask_jarvis(prompt)

def get_bgmi_tips(topic="general"):
    # Gives BGMI tips and tricks for better gameplay
    prompt = f"Give 5 pro tips for BGMI (Battlegrounds Mobile India) about '{topic}'. Practical and specific. Brief."
    return ask_jarvis(prompt)

def get_freefire_tips(topic="general"):
    # Gives Free Fire tips and tricks for better gameplay
    prompt = f"Give 5 pro tips for Free Fire about '{topic}'. Practical and specific. Brief."
    return ask_jarvis(prompt)

def get_game_review(game):
    # Gives brief AI review and rating of given game
    prompt = f"Give a brief review of the game '{game}'. Include: Genre, Rating/10, Pros, Cons, Worth playing? Keep it concise."
    return ask_jarvis(prompt)

def find_game_servers(game):
    # Checks server status for popular games
    try:
        query = requests.utils.quote(f"{game} server status")
        webbrowser.open(f"https://www.google.com/search?q={query}")
        return f"Checking server status for '{game}' Sir!"
    except Exception as e:
        return f"Error: {e}"

def get_gaming_setup_advice(budget="20000"):
    # Gives gaming peripheral recommendations within budget in INR
    prompt = f"Recommend gaming peripherals (headset, mouse, keyboard, mousepad) within ₹{budget} budget in India. Brief."
    return ask_jarvis(prompt)

def handle_gaming_command(command):
    cmd = command.lower()

    if any(p in cmd for p in ["game walkthrough", "walkthrough for", "how to complete"]):
        game = cmd.replace("game walkthrough for","").replace("walkthrough for","").replace("how to complete","").strip()
        return find_walkthrough(game or "gta 5")
    elif any(p in cmd for p in ["cheat codes", "cheats for", "game cheats"]):
        parts = cmd.replace("cheat codes for","").replace("cheats for","").replace("game cheats for","").strip().split(" on ")
        game = parts[0].strip()
        platform = parts[1].strip() if len(parts) > 1 else "PC"
        return find_cheat_codes(game or "gta 5", platform)
    elif any(p in cmd for p in ["optimize gaming", "gaming setup", "improve gaming performance"]):
        return optimize_gaming_setup()
    elif any(p in cmd for p in ["boost fps", "increase fps", "fps tips", "low fps"]):
        game = cmd.replace("boost fps for","").replace("increase fps for","").replace("fps tips for","").replace("boost fps","").replace("increase fps","").replace("fps tips","").strip()
        return boost_fps(game or "general")
    elif any(p in cmd for p in ["gaming news", "game news", "latest games"]):
        return get_gaming_news()
    elif any(p in cmd for p in ["esports scores", "esports results", "tournament scores"]):
        return get_esports_scores()
    elif any(p in cmd for p in ["steam games", "recommend game", "game recommendation"]):
        genre = cmd.replace("steam games for","").replace("recommend game for","").replace("game recommendation for","").replace("steam games","").replace("recommend game","").strip()
        return get_steam_recommendations(genre or "action")
    elif any(p in cmd for p in ["bgmi tips", "bgmi tricks", "pubg tips", "battlegrounds tips"]):
        topic = cmd.replace("bgmi tips for","").replace("bgmi tricks for","").replace("pubg tips for","").replace("bgmi tips","").replace("bgmi tricks","").strip()
        return get_bgmi_tips(topic or "general")
    elif any(p in cmd for p in ["free fire tips", "freefire tips", "free fire tricks"]):
        topic = cmd.replace("free fire tips for","").replace("freefire tips for","").replace("free fire tips","").strip()
        return get_freefire_tips(topic or "general")
    elif any(p in cmd for p in ["game review", "review game", "is game good"]):
        game = cmd.replace("game review for","").replace("review game","").replace("is game good","").replace("game review","").strip()
        return get_game_review(game or "valorant")
    elif any(p in cmd for p in ["server status", "game servers", "is server down"]):
        game = cmd.replace("server status for","").replace("game servers for","").replace("is server down for","").replace("server status","").strip()
        return find_game_servers(game or "valorant")
    elif any(p in cmd for p in ["gaming setup advice", "gaming peripherals", "buy gaming"]):
        budget = next((w for w in cmd.split() if w.isdigit()), "20000")
        return get_gaming_setup_advice(budget)

    return None