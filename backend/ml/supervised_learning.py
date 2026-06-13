import os
import sys
sys.path.append("E:/JARVIS")
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
import joblib
import sqlite3
import datetime
from dotenv import load_dotenv

load_dotenv("config/.env")

DB_PATH = "E:/JARVIS/logs/jarvis.db"
MODEL_PATH = "E:/JARVIS/logs/jarvis_model.pkl"
ENCODER_PATH = "E:/JARVIS/logs/jarvis_encoder.pkl"

def get_training_data():
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("""
            SELECT user_input, timestamp 
            FROM conversations 
            ORDER BY timestamp DESC 
            LIMIT 1000
        """)
        rows = cursor.fetchall()
        conn.close()
        return rows
    except Exception as e:
        print(f"Data error: {str(e)}")
        return []

def extract_features(timestamp):
    try:
        dt = datetime.datetime.strptime(
            timestamp, 
            "%Y-%m-%d %H:%M:%S"
        )
        return {
            "hour": dt.hour,
            "day_of_week": dt.weekday(),
            "minute": dt.minute
        }
    except:
        return {"hour": 0, "day_of_week": 0, "minute": 0}

def categorize_command(command):
    command = command.lower()
    if any(w in command for w in ["weather", "temperature", "forecast"]):
        return "weather"
    elif any(w in command for w in ["news", "headlines"]):
        return "news"
    elif any(w in command for w in ["play", "music", "song"]):
        return "music"
    elif any(w in command for w in ["time", "date"]):
        return "time"
    elif any(w in command for w in ["joke", "funny"]):
        return "entertainment"
    elif any(w in command for w in ["crypto", "bitcoin", "stock"]):
        return "finance"
    elif any(w in command for w in ["email", "gmail", "calendar"]):
        return "productivity"
    else:
        return "general"

def train_model():
    try:
        data = get_training_data()
        if len(data) < 10:
            return "Not enough data to train Sir! Keep using JARVIS!"

        # Prepare training data
        features = []
        labels = []

        for command, timestamp in data:
            feature = extract_features(timestamp)
            features.append([
                feature["hour"],
                feature["day_of_week"],
                feature["minute"]
            ])
            labels.append(categorize_command(command))

        # Train model
        X = np.array(features)
        le = LabelEncoder()
        y = le.fit_transform(labels)

        model = RandomForestClassifier(
            n_estimators=100,
            random_state=42
        )
        model.fit(X, y)

        # Save model
        joblib.dump(model, MODEL_PATH)
        joblib.dump(le, ENCODER_PATH)

        return f"JARVIS has learned from {len(data)} interactions Sir!"

    except Exception as e:
        return f"Training error Sir! {str(e)}"

def predict_next_command():
    try:
        if not os.path.exists(MODEL_PATH):
            return "Please train the model first Sir!"

        model = joblib.load(MODEL_PATH)
        le = joblib.load(ENCODER_PATH)

        now = datetime.datetime.now()
        features = [[
            now.hour,
            now.weekday(),
            now.minute
        ]]

        prediction = model.predict(features)
        category = le.inverse_transform(prediction)[0]

        responses = {
            "weather": "Based on your habits Sir, you might want to check the weather!",
            "news": "Based on your habits Sir, you might want to check the news!",
            "music": "Based on your habits Sir, you might want to play some music!",
            "time": "Based on your habits Sir, you might want to check the time!",
            "entertainment": "Based on your habits Sir, you might want a joke!",
            "finance": "Based on your habits Sir, you might want to check crypto prices!",
            "productivity": "Based on your habits Sir, you might want to check your emails!",
            "general": "Based on your habits Sir, how can I assist you?"
        }

        return responses.get(category, "How can I assist you Sir?")

    except Exception as e:
        return f"Prediction error Sir! {str(e)}"

def get_usage_stats():
    try:
        data = get_training_data()
        if not data:
            return "No usage data found Sir!"

        categories = [categorize_command(cmd) for cmd, _ in data]
        from collections import Counter
        counts = Counter(categories)

        stats = "Your JARVIS usage stats Sir! "
        for category, count in counts.most_common():
            stats += f"{category}: {count} times. "

        return stats

    except Exception as e:
        return f"Stats error Sir! {str(e)}"

# Test
if __name__ == "__main__":
    print("Testing Supervised ML...")
    print(train_model())
    print(predict_next_command())
    print(get_usage_stats())