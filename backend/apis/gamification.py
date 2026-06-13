# backend/apis/gamification.py
# NIKE Agent - Gamification (Phase 22)

import json
import os
import datetime
import random
from backend.ai.groq_brain import ask_jarvis

STATS_FILE = "config/gamification.json"

LEVELS = {
    0:    "Rookie",
    500:  "Apprentice",
    1500: "Warrior",
    3000: "Champion",
    6000: "Elite",
    10000:"Legend",
    20000:"Iron Man"
}

BADGES = {
    "first_command":     {"name": "First Command",     "desc": "Used JARVIS for the first time",       "icon": "🎯"},
    "streak_3":          {"name": "3 Day Streak",       "desc": "Used JARVIS 3 days in a row",          "icon": "🔥"},
    "streak_7":          {"name": "Week Warrior",       "desc": "Used JARVIS 7 days in a row",          "icon": "⚡"},
    "streak_30":         {"name": "Monthly Master",     "desc": "Used JARVIS 30 days in a row",         "icon": "👑"},
    "commands_10":       {"name": "Getting Started",    "desc": "Used 10 commands",                     "icon": "✅"},
    "commands_100":      {"name": "Power User",         "desc": "Used 100 commands",                    "icon": "💪"},
    "commands_1000":     {"name": "JARVIS Veteran",     "desc": "Used 1000 commands",                   "icon": "🏆"},
    "points_1000":       {"name": "Point Collector",   "desc": "Earned 1000 points",                   "icon": "💎"},
    "points_5000":       {"name": "High Scorer",        "desc": "Earned 5000 points",                   "icon": "🌟"},
    "level_champion":    {"name": "Champion",           "desc": "Reached Champion level",               "icon": "🥇"},
    "level_ironman":     {"name": "Iron Man Mode",      "desc": "Reached Iron Man level",               "icon": "⚙️"},
    "diary_writer":      {"name": "Diary Writer",       "desc": "Wrote 7 diary entries",                "icon": "📓"},
    "fitness_fan":       {"name": "Fitness Fan",        "desc": "Used fitness features 10 times",       "icon": "💪"},
    "music_lover":       {"name": "Music Lover",        "desc": "Used music features 10 times",         "icon": "🎵"},
    "developer":         {"name": "Developer",          "desc": "Used developer tools 10 times",        "icon": "👨‍💻"},
}

DAILY_CHALLENGES = [
    "Use JARVIS to learn one new vocabulary word",
    "Ask JARVIS for a workout plan and do it",
    "Write a diary entry with JARVIS",
    "Get a motivational quote and write it down",
    "Use JARVIS to find news about AI today",
    "Ask JARVIS for a brain teaser and solve it",
    "Use voice commands only for 30 minutes",
    "Ask JARVIS to generate flashcards on any topic",
    "Check your BMI with JARVIS",
    "Ask JARVIS for a coding challenge and solve it",
    "Use JARVIS to plan a workout routine",
    "Ask JARVIS for 5 things about your favourite topic",
    "Get JARVIS to write a poem for someone",
    "Ask JARVIS for today in history",
    "Use JARVIS to find a new podcast",
]

# ── Load/Save ────────────────────────────────────────────────
def load_stats():
    # Loads gamification stats from file
    try:
        if os.path.exists(STATS_FILE):
            with open(STATS_FILE, "r") as f:
                return json.load(f)
        return {
            "points": 0,
            "level": "Rookie",
            "commands_used": 0,
            "streak": 0,
            "last_used": "",
            "badges": ["first_command"],
            "challenges_completed": 0,
            "feature_usage": {},
            "all_time_best_streak": 0
        }
    except:
        return {}

def save_stats(data):
    # Saves gamification stats to file
    os.makedirs("config", exist_ok=True)
    with open(STATS_FILE, "w") as f:
        json.dump(data, f, indent=2)

# ── Points System ────────────────────────────────────────────
def award_points(action="command", points=10):
    # Awards points for using JARVIS features and checks for level up
    try:
        stats = load_stats()
        stats["points"] = stats.get("points", 0) + points
        stats["commands_used"] = stats.get("commands_used", 0) + 1

        # Update streak
        today = datetime.datetime.now().strftime("%Y-%m-%d")
        last = stats.get("last_used", "")
        yesterday = (datetime.datetime.now() - datetime.timedelta(days=1)).strftime("%Y-%m-%d")
        if last == yesterday:
            stats["streak"] = stats.get("streak", 0) + 1
        elif last != today:
            stats["streak"] = 1
        stats["last_used"] = today
        stats["all_time_best_streak"] = max(stats.get("all_time_best_streak", 0), stats["streak"])

        # Update level
        for threshold in sorted(LEVELS.keys(), reverse=True):
            if stats["points"] >= threshold:
                stats["level"] = LEVELS[threshold]
                break

        # Track feature usage
        if action != "command":
            usage = stats.get("feature_usage", {})
            usage[action] = usage.get(action, 0) + 1
            stats["feature_usage"] = usage

        save_stats(stats)
        return stats
    except Exception as e:
        return {}

# ── Badge Checker ────────────────────────────────────────────
def check_and_award_badges():
    # Checks if any new badges should be unlocked
    try:
        stats = load_stats()
        earned = stats.get("badges", [])
        new_badges = []

        checks = {
            "streak_3":       stats.get("streak", 0) >= 3,
            "streak_7":       stats.get("streak", 0) >= 7,
            "streak_30":      stats.get("streak", 0) >= 30,
            "commands_10":    stats.get("commands_used", 0) >= 10,
            "commands_100":   stats.get("commands_used", 0) >= 100,
            "commands_1000":  stats.get("commands_used", 0) >= 1000,
            "points_1000":    stats.get("points", 0) >= 1000,
            "points_5000":    stats.get("points", 0) >= 5000,
            "level_champion": stats.get("level") in ["Champion", "Elite", "Legend", "Iron Man"],
            "level_ironman":  stats.get("level") == "Iron Man",
            "fitness_fan":    stats.get("feature_usage", {}).get("fitness", 0) >= 10,
            "music_lover":    stats.get("feature_usage", {}).get("music", 0) >= 10,
            "developer":      stats.get("feature_usage", {}).get("developer", 0) >= 10,
        }

        for badge_key, condition in checks.items():
            if condition and badge_key not in earned:
                earned.append(badge_key)
                new_badges.append(badge_key)

        stats["badges"] = earned
        save_stats(stats)
        return new_badges
    except:
        return []

# ── Daily Challenge ──────────────────────────────────────────
def get_daily_challenge():
    # Returns today's daily challenge based on date
    try:
        today = datetime.datetime.now()
        challenge_idx = today.day % len(DAILY_CHALLENGES)
        challenge = DAILY_CHALLENGES[challenge_idx]
        return f"Today's Challenge Sir:\n🎯 {challenge}\n\nComplete it to earn 50 bonus points!"
    except Exception as e:
        return f"Error: {e}"

def complete_challenge():
    # Marks today's challenge as complete and awards bonus points
    stats = award_points("challenge", 50)
    stats_data = load_stats()
    stats_data["challenges_completed"] = stats_data.get("challenges_completed", 0) + 1
    save_stats(stats_data)
    return f"Challenge completed! +50 points Sir! Total points: {stats_data.get('points', 0)} 🎯"

# ── Streak Tracker ───────────────────────────────────────────
def get_streak_info():
    # Shows current streak and best streak
    try:
        stats = load_stats()
        streak = stats.get("streak", 0)
        best = stats.get("all_time_best_streak", 0)
        return f"Current streak: {streak} days 🔥\nBest streak: {best} days 👑\nKeep it up Sir!"
    except Exception as e:
        return f"Error: {e}"

# ── Leaderboard / Stats ──────────────────────────────────────
def get_leaderboard():
    # Shows personal stats dashboard and all-time records
    try:
        stats = load_stats()
        points = stats.get("points", 0)
        level = stats.get("level", "Rookie")
        commands = stats.get("commands_used", 0)
        streak = stats.get("streak", 0)
        best_streak = stats.get("all_time_best_streak", 0)
        badges = stats.get("badges", [])
        challenges = stats.get("challenges_completed", 0)

        next_level_pts = 0
        for threshold in sorted(LEVELS.keys()):
            if points < threshold:
                next_level_pts = threshold
                break

        result = f"""
⚡ JARVIS STATS — ROUNIT RAJ
{'='*30}
🏆 Level: {level}
💎 Points: {points}{f' / {next_level_pts} to next level' if next_level_pts else ' (MAX LEVEL!)'}
📊 Commands Used: {commands}
🔥 Current Streak: {streak} days
👑 Best Streak: {best_streak} days
🎯 Challenges Done: {challenges}
🏅 Badges: {len(badges)}/{len(BADGES)}
{'='*30}
        """
        return result.strip()
    except Exception as e:
        return f"Error: {e}"

# ── Badges Display ───────────────────────────────────────────
def show_badges():
    # Shows all earned and unearned badges
    try:
        stats = load_stats()
        earned = stats.get("badges", [])
        result = "🏅 YOUR BADGES Sir:\n\n"
        result += "✅ EARNED:\n"
        for key in earned:
            if key in BADGES:
                b = BADGES[key]
                result += f"{b['icon']} {b['name']} — {b['desc']}\n"
        result += "\n🔒 LOCKED:\n"
        for key, b in BADGES.items():
            if key not in earned:
                result += f"🔒 {b['name']} — {b['desc']}\n"
        return result
    except Exception as e:
        return f"Error: {e}"

# ── Level Info ───────────────────────────────────────────────
def get_level_info():
    # Shows current level and points needed for next level
    try:
        stats = load_stats()
        points = stats.get("points", 0)
        level = stats.get("level", "Rookie")
        result = f"Level: {level} ({points} points) Sir!\n\nAll levels:\n"
        for pts, lvl in sorted(LEVELS.items()):
            status = "✅" if points >= pts else "🔒"
            result += f"{status} {lvl} — {pts} points\n"
        return result
    except Exception as e:
        return f"Error: {e}"

# ── Auto Award on Every Command ──────────────────────────────
def auto_award():
    # Auto awards 10 points and checks badges on every JARVIS command
    stats = award_points("command", 10)
    new_badges = check_and_award_badges()
    if new_badges:
        badge_names = [BADGES[b]["name"] for b in new_badges if b in BADGES]
        return f"🏅 New badge unlocked: {', '.join(badge_names)} Sir!"
    return None

# ── Command Handler ──────────────────────────────────────────
def handle_gamification_command(command):
    cmd = command.lower()

    if any(p in cmd for p in ["my stats", "jarvis stats", "my score", "show stats"]):
        return get_leaderboard()
    elif any(p in cmd for p in ["my badges", "show badges", "earned badges"]):
        return show_badges()
    elif any(p in cmd for p in ["daily challenge", "today challenge", "my challenge"]):
        return get_daily_challenge()
    elif any(p in cmd for p in ["complete challenge", "challenge done", "finished challenge"]):
        return complete_challenge()
    elif any(p in cmd for p in ["my streak", "streak info", "how many days"]):
        return get_streak_info()
    elif any(p in cmd for p in ["my level", "what level", "level info", "show level"]):
        return get_level_info()
    elif any(p in cmd for p in ["leaderboard", "my rank", "ranking"]):
        return get_leaderboard()

    return None