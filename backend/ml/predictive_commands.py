import os
import sys
sys.path.append("E:/JARVIS")
import sqlite3
import datetime
from collections import Counter
from dotenv import load_dotenv

load_dotenv("config/.env")

DB_PATH = "E:/JARVIS/logs/jarvis.db"

def get_command_history():
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("""
            SELECT user_input, timestamp
            FROM conversations
            ORDER BY timestamp DESC
            LIMIT 500
        """)
        rows = cursor.fetchall()
        conn.close()
        return rows
    except Exception as e:
        print(f"History error: {str(e)}")
        return []

def predict_by_time():
    try:
        data = get_command_history()
        if not data:
            return None

        now = datetime.datetime.now()
        current_hour = now.hour
        current_day = now.weekday()

        # Find commands at similar time
        similar_commands = []
        for command, timestamp in data:
            try:
                dt = datetime.datetime.strptime(
                    timestamp,
                    "%Y-%m-%d %H:%M:%S"
                )
                # Match hour and day
                if abs(dt.hour - current_hour) <= 1 and dt.weekday() == current_day:
                    similar_commands.append(command)
            except:
                pass

        if not similar_commands:
            return None

        # Get most common command
        most_common = Counter(similar_commands).most_common(1)[0][0]
        return most_common

    except Exception as e:
        return None

def get_proactive_suggestion():
    try:
        predicted = predict_by_time()
        if not predicted:
            return None

        now = datetime.datetime.now()
        hour = now.hour

        # Time based suggestions
        if 6 <= hour <= 9:
            return f"Good morning Sir! Based on your routine, shall I give you the morning briefing?"
        elif 9 <= hour <= 12:
            return f"Good morning Sir! You usually '{predicted}' at this time. Shall I do that?"
        elif 12 <= hour <= 14:
            return f"Good afternoon Sir! You usually '{predicted}' around lunch time. Shall I proceed?"
        elif 17 <= hour <= 20:
            return f"Good evening Sir! You usually '{predicted}' at this time. Shall I do that?"
        elif 20 <= hour <= 23:
            return f"Good evening Sir! You usually '{predicted}' at night. Shall I proceed?"
        else:
            return f"Sir, based on your patterns you usually '{predicted}' now. Shall I do that?"

    except Exception as e:
        return None

def get_morning_briefing_suggestion():
    try:
        now = datetime.datetime.now()
        hour = now.hour

        if 6 <= hour <= 10:
            return """Good morning Sir! 
            Here is your morning briefing suggestion!
            Shall I check weather, news, 
            emails and calendar for you?"""
        return None

    except Exception as e:
        return None

# Test
if __name__ == "__main__":
    print("Testing Predictive Commands...")
    print(get_proactive_suggestion())
    print(get_morning_briefing_suggestion())