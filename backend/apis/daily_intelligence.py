# backend/apis/daily_intelligence.py
# KRONOS Agent - Daily Intelligence (Phase 20)

import json
import os
import datetime
import schedule
import threading
import time
from backend.ai.groq_brain import ask_jarvis
import requests

DIARY_FILE = "config/diary.json"
DATES_FILE = "config/important_dates.json"
TOPICS_FILE = "config/topic_tracker.json"
MOOD_FILE = "config/mood_history.json"

# ── Load/Save Helpers ────────────────────────────────────────
def load_json(filepath, default):
    # Loads JSON file or returns default if not found
    try:
        if os.path.exists(filepath):
            with open(filepath, "r") as f:
                return json.load(f)
        return default
    except:
        return default

def save_json(filepath, data):
    # Saves data to JSON file
    os.makedirs("config", exist_ok=True)
    with open(filepath, "w") as f:
        json.dump(data, f, indent=2)

# ── Daily Diary ──────────────────────────────────────────────
def write_diary_entry(entry=None):
    # Writes or auto-generates today's diary entry and saves it
    try:
        today = datetime.datetime.now().strftime("%Y-%m-%d")
        diary = load_json(DIARY_FILE, {})
        if not entry:
            prompt = f"Write a short reflective diary entry for today {today}. First person, thoughtful, 3-4 sentences."
            entry = ask_jarvis(prompt)
        diary[today] = {"entry": entry, "time": datetime.datetime.now().strftime("%H:%M")}
        save_json(DIARY_FILE, diary)
        return f"Diary entry saved for {today} Sir!\n{entry}"
    except Exception as e:
        return f"Error: {e}"

def read_diary(date=None):
    # Reads diary entry for given date or today
    try:
        diary = load_json(DIARY_FILE, {})
        date = date or datetime.datetime.now().strftime("%Y-%m-%d")
        entry = diary.get(date)
        if entry:
            return f"Diary for {date}:\n{entry['entry']}"
        return f"No diary entry found for {date} Sir!"
    except Exception as e:
        return f"Error: {e}"

# ── Mood Predictor ───────────────────────────────────────────
def predict_mood(text):
    # Analyzes text to predict mood and suggest an activity
    prompt = f"Analyze this text and predict the mood: '{text}'. Format: Mood: ... | Suggestion: one activity to improve or maintain mood. Brief."
    result = ask_jarvis(prompt)
    today = datetime.datetime.now().strftime("%Y-%m-%d")
    mood_history = load_json(MOOD_FILE, {})
    mood_history[today] = {"text": text[:50], "result": result}
    save_json(MOOD_FILE, mood_history)
    return result

# ── Personalized Jokes ───────────────────────────────────────
def get_personalized_joke():
    # Tells a joke based on topics you've discussed with JARVIS
    topics = load_json(TOPICS_FILE, {})
    top_topics = sorted(topics.items(), key=lambda x: x[1], reverse=True)[:3]
    interests = [t[0] for t in top_topics] if top_topics else ["technology", "coding", "AI"]
    prompt = f"Tell a funny joke related to {', '.join(interests)}. Keep it clean and clever."
    return ask_jarvis(prompt)

# ── Important Dates ──────────────────────────────────────────
def remember_date(event, date, notes=""):
    # Saves an important date with event name and optional notes
    try:
        dates = load_json(DATES_FILE, {})
        dates[event.lower()] = {"date": date, "notes": notes, "added": datetime.datetime.now().strftime("%Y-%m-%d")}
        save_json(DATES_FILE, dates)
        return f"Remembered: {event} on {date} Sir!"
    except Exception as e:
        return f"Error: {e}"

def recall_date(event):
    # Recalls a saved important date by event name
    try:
        dates = load_json(DATES_FILE, {})
        date_info = dates.get(event.lower())
        if date_info:
            return f"{event}: {date_info['date']}{' — '+date_info['notes'] if date_info['notes'] else ''} Sir!"
        return f"No date found for '{event}' Sir!"
    except Exception as e:
        return f"Error: {e}"

def list_important_dates():
    # Lists all saved important dates
    try:
        dates = load_json(DATES_FILE, {})
        if not dates:
            return "No important dates saved Sir!"
        result = "Important dates Sir:\n"
        for event, info in dates.items():
            result += f"• {event}: {info['date']}\n"
        return result
    except Exception as e:
        return f"Error: {e}"

# ── Learning Suggester ───────────────────────────────────────
def suggest_learning():
    # Suggests what to learn today based on tracked topics
    topics = load_json(TOPICS_FILE, {})
    top_topics = sorted(topics.items(), key=lambda x: x[1], reverse=True)[:3]
    interests = [t[0] for t in top_topics] if top_topics else ["python", "AI", "web development"]
    prompt = f"Suggest one specific thing to learn today based on these interests: {', '.join(interests)}. Include a free resource link. Brief."
    return ask_jarvis(prompt)

# ── Topic Tracker ────────────────────────────────────────────
def track_topic(topic):
    # Records a topic to track how often you discuss it
    try:
        topics = load_json(TOPICS_FILE, {})
        topics[topic.lower()] = topics.get(topic.lower(), 0) + 1
        save_json(TOPICS_FILE, topics)
    except:
        pass

def get_top_topics():
    # Shows your most discussed topics with JARVIS
    try:
        topics = load_json(TOPICS_FILE, {})
        if not topics:
            return "No topics tracked yet Sir!"
        sorted_topics = sorted(topics.items(), key=lambda x: x[1], reverse=True)[:10]
        result = "Your top topics Sir:\n"
        for topic, count in sorted_topics:
            result += f"• {topic}: {count} times\n"
        return result
    except Exception as e:
        return f"Error: {e}"

# ── Day Summary ──────────────────────────────────────────────
def generate_day_summary():
    # Generates an intelligent summary of today's activities
    try:
        today = datetime.datetime.now().strftime("%Y-%m-%d")
        topics = load_json(TOPICS_FILE, {})
        mood = load_json(MOOD_FILE, {}).get(today, {})
        prompt = f"Generate a brief end-of-day summary for {today}. Topics discussed: {list(topics.keys())[:5]}. Mood: {mood.get('result', 'unknown')}. Make it encouraging. 3-4 sentences."
        summary = ask_jarvis(prompt)
        diary = load_json(DIARY_FILE, {})
        diary[f"{today}_summary"] = summary
        save_json(DIARY_FILE, diary)
        return f"Day Summary — {today}:\n{summary}"
    except Exception as e:
        return f"Error: {e}"

# ── Weekly Report ────────────────────────────────────────────
def generate_weekly_report():
    # Generates a weekly activity and progress report
    try:
        topics = load_json(TOPICS_FILE, {})
        top5 = sorted(topics.items(), key=lambda x: x[1], reverse=True)[:5]
        prompt = f"Generate a weekly productivity report. Top topics this week: {[t[0] for t in top5]}. Include what was accomplished, areas to improve, and next week goals. 5-6 sentences."
        return ask_jarvis(prompt)
    except Exception as e:
        return f"Error: {e}"

# ── Monthly Report ───────────────────────────────────────────
def generate_monthly_report():
    # Generates a comprehensive monthly progress report
    try:
        topics = load_json(TOPICS_FILE, {})
        diary_count = len(load_json(DIARY_FILE, {}))
        prompt = f"Generate a monthly progress report. Total diary entries: {diary_count}. Top topics: {list(topics.keys())[:5]}. Make it motivational and insightful. 6-8 sentences."
        return ask_jarvis(prompt)
    except Exception as e:
        return f"Error: {e}"

# ── Personalized News ────────────────────────────────────────
def get_personalized_news():
    # Fetches news based on your most discussed topics
    try:
        NEWS_API_KEY = os.getenv("NEWS_API_KEY")
        topics = load_json(TOPICS_FILE, {})
        top_topic = sorted(topics.items(), key=lambda x: x[1], reverse=True)[0][0] if topics else "technology"
        url = f"https://newsapi.org/v2/everything?q={top_topic}&pageSize=3&language=en&apiKey={NEWS_API_KEY}"
        response = requests.get(url, timeout=10)
        data = response.json()
        if data.get("articles"):
            headlines = [a["title"] for a in data["articles"][:3]]
            result = f"Personalized news for '{top_topic}' Sir:\n"
            result += "\n".join([f"{i+1}. {h}" for i, h in enumerate(headlines)])
            return result
        return "Could not fetch personalized news Sir!"
    except Exception as e:
        return f"Error: {e}"

# ── Auto Scheduler ───────────────────────────────────────────
def start_auto_scheduler():
    # Starts background scheduler for auto reports at 11PM and Sunday
    def run_scheduler():
        schedule.every().day.at("23:00").do(generate_day_summary)
        schedule.every().sunday.at("20:00").do(generate_weekly_report)
        while True:
            schedule.run_pending()
            time.sleep(60)
    thread = threading.Thread(target=run_scheduler, daemon=True)
    thread.start()
    return "Auto scheduler started Sir! Day summary at 11PM, weekly report on Sundays."

# ── Command Handler ──────────────────────────────────────────
def handle_kronos_command(command):
    cmd = command.lower()

    if any(p in cmd for p in ["write diary", "diary entry", "add diary"]):
        entry = cmd.replace("write diary","").replace("diary entry","").replace("add diary","").strip()
        return write_diary_entry(entry or None)
    elif any(p in cmd for p in ["read diary", "show diary", "my diary"]):
        return read_diary()
    elif any(p in cmd for p in ["my mood", "predict mood", "how am i feeling", "analyze my mood"]):
        text = cmd.replace("my mood","").replace("predict mood","").replace("how am i feeling","").replace("analyze my mood","").strip()
        return predict_mood(text or command)
    elif any(p in cmd for p in ["personalized joke", "joke for me", "tell joke based"]):
        return get_personalized_joke()
    elif any(p in cmd for p in ["remember date", "important date", "save date"]):
        parts = cmd.replace("remember date","").replace("important date","").replace("save date","").strip().split(" on ")
        event = parts[0].strip()
        date = parts[1].strip() if len(parts) > 1 else datetime.datetime.now().strftime("%d-%m-%Y")
        return remember_date(event, date)
    elif any(p in cmd for p in ["recall date", "when is", "date of"]):
        event = cmd.replace("recall date for","").replace("when is","").replace("date of","").strip()
        return recall_date(event)
    elif any(p in cmd for p in ["list dates", "important dates", "all dates"]):
        return list_important_dates()
    elif any(p in cmd for p in ["suggest learning", "what should i learn", "learning suggestion"]):
        return suggest_learning()
    elif any(p in cmd for p in ["top topics", "my topics", "what do i talk about"]):
        return get_top_topics()
    elif any(p in cmd for p in ["day summary", "today summary", "end of day"]):
        return generate_day_summary()
    elif any(p in cmd for p in ["weekly report", "this week report", "week summary"]):
        return generate_weekly_report()
    elif any(p in cmd for p in ["monthly report", "this month report", "month summary"]):
        return generate_monthly_report()
    elif any(p in cmd for p in ["personalized news", "news for me", "my news feed"]):
        return get_personalized_news()
    elif any(p in cmd for p in ["start scheduler", "auto reports", "enable auto summary"]):
        return start_auto_scheduler()

    return None