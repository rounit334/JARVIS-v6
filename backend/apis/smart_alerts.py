# backend/apis/smart_alerts.py
# ZEUS Agent - Smart Alerts (Phase 16)

import requests
import json
import os
import datetime
import threading
import webbrowser
from backend.ai.groq_brain import ask_jarvis
from dotenv import load_dotenv

load_dotenv("config/.env")

NEWS_API_KEY = os.getenv("NEWS_API_KEY")
ALERTS_FILE = "config/alerts.json"

# ── Load/Save Alerts ─────────────────────────────────────────
def load_alerts():
    try:
        if os.path.exists(ALERTS_FILE):
            with open(ALERTS_FILE, "r") as f:
                return json.load(f)
        return {"birthdays": [], "anniversaries": [], "bills": [], "exams": [], "custom": []}
    except:
        return {"birthdays": [], "anniversaries": [], "bills": [], "exams": [], "custom": []}

def save_alerts(data):
    try:
        os.makedirs("config", exist_ok=True)
        with open(ALERTS_FILE, "w") as f:
            json.dump(data, f, indent=2)
    except Exception as e:
        print(f"Alert save error: {e}")

# ── Daily Newspaper Summary ──────────────────────────────────
def get_daily_newspaper():
    try:
        url = f"https://newsapi.org/v2/top-headlines?country=in&pageSize=5&apiKey={NEWS_API_KEY}"
        response = requests.get(url, timeout=10)
        data = response.json()
        if data.get("articles"):
            headlines = [a["title"] for a in data["articles"][:5]]
            summary = "\n".join([f"{i+1}. {h}" for i, h in enumerate(headlines)])
            return f"Today's top headlines Sir:\n{summary}"
        return "Could not fetch news Sir!"
    except Exception as e:
        return f"Error: {e}"

# ── Stock Market Alert ───────────────────────────────────────
def get_stock_alert(symbol="NIFTY"):
    try:
        webbrowser.open(f"https://finance.yahoo.com/quote/{symbol}.NS")
        prompt = f"Give a brief summary of current {symbol} stock market situation in India. 2-3 lines only."
        return ask_jarvis(prompt)
    except Exception as e:
        return f"Error: {e}"

# ── Cricket Match Alert ──────────────────────────────────────
def get_cricket_score():
    try:
        webbrowser.open("https://www.cricbuzz.com/cricket-match/live-scores")
        return "Opening live cricket scores Sir!"
    except Exception as e:
        return f"Error: {e}"

# ── Real-time Location Weather ───────────────────────────────
def get_location_weather(city=None):
    try:
        if not city:
            try:
                loc = requests.get("https://ipapi.co/json/", timeout=5).json()
                city = loc.get("city", "Jaipur")
            except:
                city = "Jaipur"
        url = f"https://wttr.in/{requests.utils.quote(city)}?format=3"
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            return f"Weather in {city}: {response.text.strip()} Sir!"
        return f"Could not fetch weather for {city} Sir!"
    except Exception as e:
        return f"Error: {e}"

# ── Weather Alert ────────────────────────────────────────────
def get_weather_alert(city=None):
    try:
        if not city:
            try:
                loc = requests.get("https://ipapi.co/json/", timeout=5).json()
                city = loc.get("city", "Jaipur")
            except:
                city = "Jaipur"
        url = f"https://wttr.in/{requests.utils.quote(city)}?format=%C+%t+%w+%h"
        response = requests.get(url, timeout=10)
        weather = response.text.strip() if response.status_code == 200 else "unavailable"
        prompt = f"Weather in {city} is: {weather}. Should I carry umbrella or take any precaution? Brief advice."
        return ask_jarvis(prompt)
    except Exception as e:
        return f"Error: {e}"

# ── Birthday Alert ───────────────────────────────────────────
def add_birthday(name, date):
    try:
        alerts = load_alerts()
        alerts["birthdays"].append({"name": name, "date": date})
        save_alerts(alerts)
        return f"Birthday reminder added for {name} on {date} Sir!"
    except Exception as e:
        return f"Error: {e}"

def check_birthdays():
    try:
        alerts = load_alerts()
        today = datetime.datetime.now().strftime("%m-%d")
        upcoming = []
        for b in alerts["birthdays"]:
            try:
                bday = datetime.datetime.strptime(b["date"], "%d-%m").strftime("%m-%d")
                if bday == today:
                    upcoming.append(f"🎂 TODAY is {b['name']}'s birthday Sir!")
                else:
                    days_left = (datetime.datetime.strptime(bday, "%m-%d") -
                                datetime.datetime.strptime(today, "%m-%d")).days
                    if 0 < days_left <= 7:
                        upcoming.append(f"🎂 {b['name']}'s birthday in {days_left} days!")
            except:
                continue
        return "\n".join(upcoming) if upcoming else "No upcoming birthdays in next 7 days Sir!"
    except Exception as e:
        return f"Error: {e}"

# ── Anniversary Alert ────────────────────────────────────────
def add_anniversary(name, date):
    try:
        alerts = load_alerts()
        alerts["anniversaries"].append({"name": name, "date": date})
        save_alerts(alerts)
        return f"Anniversary reminder added for {name} on {date} Sir!"
    except Exception as e:
        return f"Error: {e}"

def check_anniversaries():
    try:
        alerts = load_alerts()
        today = datetime.datetime.now().strftime("%m-%d")
        upcoming = []
        for a in alerts["anniversaries"]:
            try:
                aday = datetime.datetime.strptime(a["date"], "%d-%m").strftime("%m-%d")
                if aday == today:
                    upcoming.append(f"💍 TODAY is {a['name']}'s anniversary Sir!")
                else:
                    days_left = (datetime.datetime.strptime(aday, "%m-%d") -
                                datetime.datetime.strptime(today, "%m-%d")).days
                    if 0 < days_left <= 7:
                        upcoming.append(f"💍 {a['name']}'s anniversary in {days_left} days!")
            except:
                continue
        return "\n".join(upcoming) if upcoming else "No upcoming anniversaries Sir!"
    except Exception as e:
        return f"Error: {e}"

# ── Bill Payment Alert ───────────────────────────────────────
def add_bill(name, due_date, amount=""):
    try:
        alerts = load_alerts()
        alerts["bills"].append({"name": name, "due_date": due_date, "amount": amount})
        save_alerts(alerts)
        return f"Bill reminder added: {name} due on {due_date}{' for ₹'+amount if amount else ''} Sir!"
    except Exception as e:
        return f"Error: {e}"

def check_bills():
    try:
        alerts = load_alerts()
        today = datetime.datetime.now()
        upcoming = []
        for b in alerts["bills"]:
            try:
                due = datetime.datetime.strptime(b["due_date"], "%d-%m-%Y")
                days_left = (due - today).days
                if days_left < 0:
                    upcoming.append(f"⚠️ OVERDUE: {b['name']} was due {abs(days_left)} days ago!")
                elif days_left <= 5:
                    upcoming.append(f"💸 {b['name']} due in {days_left} days{' — ₹'+b['amount'] if b['amount'] else ''}!")
            except:
                continue
        return "\n".join(upcoming) if upcoming else "No upcoming bill payments Sir!"
    except Exception as e:
        return f"Error: {e}"

# ── Exam Date Reminder ───────────────────────────────────────
def add_exam(name, date):
    try:
        alerts = load_alerts()
        alerts["exams"].append({"name": name, "date": date})
        save_alerts(alerts)
        return f"Exam reminder added: {name} on {date} Sir!"
    except Exception as e:
        return f"Error: {e}"

def check_exams():
    try:
        alerts = load_alerts()
        today = datetime.datetime.now()
        upcoming = []
        for e in alerts["exams"]:
            try:
                exam_date = datetime.datetime.strptime(e["date"], "%d-%m-%Y")
                days_left = (exam_date - today).days
                if 0 <= days_left <= 30:
                    upcoming.append(f"📚 {e['name']} exam in {days_left} days! Study hard Sir!")
            except:
                continue
        return "\n".join(upcoming) if upcoming else "No upcoming exams in next 30 days Sir!"
    except Exception as e:
        return f"Error: {e}"

# ── Check All Alerts ─────────────────────────────────────────
def check_all_alerts():
    results = []
    b = check_birthdays()
    a = check_anniversaries()
    bi = check_bills()
    e = check_exams()
    if "No upcoming" not in b: results.append(b)
    if "No upcoming" not in a: results.append(a)
    if "No upcoming" not in bi: results.append(bi)
    if "No upcoming" not in e: results.append(e)
    return "\n".join(results) if results else "No alerts for today Sir! All clear."

# ── Command Handler ──────────────────────────────────────────
def handle_alerts_command(command):
    cmd = command.lower()

    if any(p in cmd for p in ["daily news", "newspaper", "morning news", "today headlines"]):
        return get_daily_newspaper()
    elif any(p in cmd for p in ["stock alert", "market alert", "stock market", "nifty", "sensex"]):
        symbol = "NIFTY" if "nifty" in cmd else "SENSEX" if "sensex" in cmd else cmd.replace("stock alert","").replace("market alert","").replace("stock","").strip().upper() or "NIFTY"
        return get_stock_alert(symbol)
    elif any(p in cmd for p in ["cricket score", "cricket match", "live cricket", "ipl score"]):
        return get_cricket_score()
    elif any(p in cmd for p in ["weather alert", "weather warning", "should i carry umbrella"]):
        city = cmd.replace("weather alert","").replace("weather warning","").replace("should i carry umbrella","").strip()
        return get_weather_alert(city or None)
    elif any(p in cmd for p in ["current weather", "weather now", "weather in", "what is weather"]):
        city = cmd.replace("current weather in","").replace("weather now in","").replace("weather in","").replace("what is weather in","").replace("current weather","").replace("weather now","").strip()
        return get_location_weather(city or None)
    elif any(p in cmd for p in ["add birthday", "birthday reminder", "remember birthday"]):
        parts = cmd.replace("add birthday for","").replace("birthday reminder for","").replace("remember birthday of","").strip().split(" on ")
        name = parts[0].strip()
        date = parts[1].strip() if len(parts) > 1 else "01-01"
        return add_birthday(name, date)
    elif any(p in cmd for p in ["check birthdays", "upcoming birthdays", "birthday today"]):
        return check_birthdays()
    elif any(p in cmd for p in ["add anniversary", "anniversary reminder"]):
        parts = cmd.replace("add anniversary for","").replace("anniversary reminder for","").strip().split(" on ")
        name = parts[0].strip()
        date = parts[1].strip() if len(parts) > 1 else "01-01"
        return add_anniversary(name, date)
    elif any(p in cmd for p in ["check anniversary", "upcoming anniversary"]):
        return check_anniversaries()
    elif any(p in cmd for p in ["add bill", "bill reminder", "pay bill"]):
        parts = cmd.replace("add bill for","").replace("bill reminder for","").strip().split(" on ")
        name = parts[0].strip()
        date = parts[1].strip() if len(parts) > 1 else "01-01-2026"
        return add_bill(name, date)
    elif any(p in cmd for p in ["check bills", "upcoming bills", "due bills"]):
        return check_bills()
    elif any(p in cmd for p in ["add exam", "exam reminder"]):
        parts = cmd.replace("add exam for","").replace("exam reminder for","").strip().split(" on ")
        name = parts[0].strip()
        date = parts[1].strip() if len(parts) > 1 else "01-01-2026"
        return add_exam(name, date)
    elif any(p in cmd for p in ["check exams", "upcoming exams", "exam today"]):
        return check_exams()
    elif any(p in cmd for p in ["check all alerts", "any alerts", "alerts today", "what are my alerts"]):
        return check_all_alerts()

    return None