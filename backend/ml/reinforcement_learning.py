import os
import sys
sys.path.append("E:/JARVIS")
import sqlite3
import json
import datetime
from dotenv import load_dotenv

load_dotenv("config/.env")

DB_PATH = "E:/JARVIS/logs/jarvis.db"

def init_rl_table():
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS rl_feedback (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                command TEXT,
                response TEXT,
                feedback INTEGER,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        """)
        conn.commit()
        conn.close()
    except Exception as e:
        print(f"RL init error: {str(e)}")

def save_feedback(command, response, feedback):
    try:
        init_rl_table()
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO rl_feedback 
            (command, response, feedback)
            VALUES (?, ?, ?)
        """, (command, response, feedback))
        conn.commit()
        conn.close()
        return True
    except Exception as e:
        return False

def get_positive_responses(command_type):
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("""
            SELECT response, COUNT(*) as score
            FROM rl_feedback
            WHERE feedback = 1
            AND command LIKE ?
            GROUP BY response
            ORDER BY score DESC
            LIMIT 3
        """, (f"%{command_type}%",))
        rows = cursor.fetchall()
        conn.close()
        return rows
    except Exception as e:
        return []

def positive_feedback(last_command, last_response):
    try:
        save_feedback(last_command, last_response, 1)
        return "Thank you Sir! I'll remember that was a good response!"
    except Exception as e:
        return f"Feedback error Sir! {str(e)}"

def negative_feedback(last_command, last_response):
    try:
        save_feedback(last_command, last_response, -1)
        return "I apologize Sir! I'll try to do better next time!"
    except Exception as e:
        return f"Feedback error Sir! {str(e)}"

def get_rl_stats():
    try:
        init_rl_table()
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("""
            SELECT 
                SUM(CASE WHEN feedback = 1 THEN 1 ELSE 0 END) as positive,
                SUM(CASE WHEN feedback = -1 THEN 1 ELSE 0 END) as negative
            FROM rl_feedback
        """)
        row = cursor.fetchone()
        conn.close()

        positive = row[0] or 0
        negative = row[1] or 0
        total = positive + negative

        if total == 0:
            return "No feedback recorded yet Sir!"

        accuracy = round((positive / total) * 100)
        return f"JARVIS performance Sir! {positive} positive and {negative} negative feedback! Accuracy: {accuracy}%!"

    except Exception as e:
        return f"RL stats error Sir! {str(e)}"

# Test
if __name__ == "__main__":
    print("Testing Reinforcement Learning...")
    init_rl_table()
    print(get_rl_stats())