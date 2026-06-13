import sqlite3
import os
import datetime
from dotenv import load_dotenv

load_dotenv("config/.env")

# Database path
import os
DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../logs/jarvis.db")
DB_PATH = os.path.normpath(DB_PATH)

def create_database():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # Create tables
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS conversations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_input TEXT,
            jarvis_response TEXT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS reminders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            task TEXT,
            reminder_time TEXT,
            status TEXT DEFAULT 'pending',
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS settings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            key TEXT UNIQUE,
            value TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS command_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            command TEXT,
            response TEXT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()
    print("Database created successfully Sir!")

def save_conversation(user_input, jarvis_response):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO conversations (user_input, jarvis_response)
        VALUES (?, ?)
    """, (user_input, jarvis_response))
    conn.commit()
    conn.close()

def get_conversations():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM conversations ORDER BY timestamp DESC LIMIT 10")
    rows = cursor.fetchall()
    conn.close()
    return rows

def save_reminder(task, reminder_time):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO reminders (task, reminder_time)
        VALUES (?, ?)
    """, (task, reminder_time))
    conn.commit()
    conn.close()
    return f"Reminder set for {reminder_time} Sir!"

def get_reminders():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM reminders WHERE status='pending'")
    rows = cursor.fetchall()
    conn.close()
    return rows

def save_setting(key, value):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        INSERT OR REPLACE INTO settings (key, value)
        VALUES (?, ?)
    """, (key, value))
    conn.commit()
    conn.close()

def get_setting(key):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT value FROM settings WHERE key=?", (key,))
    row = cursor.fetchone()
    conn.close()
    return row[0] if row else None

def log_command(command, response):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO command_logs (command, response)
        VALUES (?, ?)
    """, (command, response))
    conn.commit()
    conn.close()

# Test
if __name__ == "__main__":
    print("Setting up JARVIS Database...")
    create_database()
    save_conversation("Hello JARVIS", "Affirmative Sir!")
    save_reminder("Team meeting", "5:00 PM")
    save_setting("theme", "dark")
    print("Database test complete Sir!")
    print(f"Conversations: {get_conversations()}")
    print(f"Reminders: {get_reminders()}")
    print(f"Theme setting: {get_setting('theme')}")