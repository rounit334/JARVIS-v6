import os
import sys
sys.path.append("E:/JARVIS")
import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
import sqlite3
import datetime
import joblib
from dotenv import load_dotenv

load_dotenv("config/.env")

DB_PATH = "E:/JARVIS/logs/jarvis.db"
CLUSTER_PATH = "E:/JARVIS/logs/jarvis_clusters.pkl"

def get_command_data():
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
        print(f"Data error: {str(e)}")
        return []

def extract_time_features(timestamp):
    try:
        dt = datetime.datetime.strptime(
            timestamp,
            "%Y-%m-%d %H:%M:%S"
        )
        return [dt.hour, dt.weekday(), dt.minute]
    except:
        return [0, 0, 0]

def find_patterns():
    try:
        data = get_command_data()
        if len(data) < 10:
            return "Not enough data Sir! Keep using JARVIS!"

        # Extract features
        features = []
        commands = []
        for command, timestamp in data:
            features.append(extract_time_features(timestamp))
            commands.append(command)

        X = np.array(features)

        # Scale features
        scaler = StandardScaler()
        X_scaled = scaler.fit_transform(X)

        # Find clusters
        n_clusters = min(4, len(data) // 5)
        kmeans = KMeans(
            n_clusters=n_clusters,
            random_state=42,
            n_init=10
        )
        kmeans.fit(X_scaled)

        # Save model
        joblib.dump({
            'kmeans': kmeans,
            'scaler': scaler,
            'commands': commands,
            'labels': kmeans.labels_
        }, CLUSTER_PATH)

        # Analyze clusters
        labels = kmeans.labels_
        cluster_info = {}

        for i, (command, label) in enumerate(zip(commands, labels)):
            if label not in cluster_info:
                cluster_info[label] = []
            cluster_info[label].append(command)

        # Generate insights
        insights = "Pattern analysis complete Sir! "
        time_labels = {
            0: "early morning",
            1: "morning",
            2: "afternoon",
            3: "evening",
            4: "night"
        }

        for cluster_id, cluster_commands in cluster_info.items():
            most_common = max(
                set(cluster_commands),
                key=cluster_commands.count
            )
            insights += f"Pattern {cluster_id + 1}: You frequently use '{most_common}'. "

        return insights

    except Exception as e:
        return f"Pattern finding error Sir! {str(e)}"

def get_routine_suggestion():
    try:
        if not os.path.exists(CLUSTER_PATH):
            return "Please run pattern analysis first Sir!"

        data = joblib.load(CLUSTER_PATH)
        kmeans = data['kmeans']
        scaler = data['scaler']
        commands = data['commands']
        labels = data['labels']

        now = datetime.datetime.now()
        current_features = scaler.transform([[
            now.hour,
            now.weekday(),
            now.minute
        ]])

        cluster = kmeans.predict(current_features)[0]

        cluster_commands = [
            cmd for cmd, label in zip(commands, labels)
            if label == cluster
        ]

        if not cluster_commands:
            return "No routine suggestions available Sir!"

        most_common = max(
            set(cluster_commands),
            key=cluster_commands.count
        )

        return f"Based on your patterns Sir, you usually '{most_common}' at this time!"

    except Exception as e:
        return f"Suggestion error Sir! {str(e)}"

def analyze_peak_hours():
    try:
        data = get_command_data()
        if not data:
            return "No data available Sir!"

        hours = []
        for _, timestamp in data:
            try:
                dt = datetime.datetime.strptime(
                    timestamp,
                    "%Y-%m-%d %H:%M:%S"
                )
                hours.append(dt.hour)
            except:
                pass

        if not hours:
            return "No hour data available Sir!"

        from collections import Counter
        hour_counts = Counter(hours)
        peak_hour = hour_counts.most_common(1)[0][0]

        # Convert to 12 hour format
        if peak_hour == 0:
            time_str = "12 AM midnight"
        elif peak_hour < 12:
            time_str = f"{peak_hour} AM"
        elif peak_hour == 12:
            time_str = "12 PM noon"
        else:
            time_str = f"{peak_hour - 12} PM"

        return f"Your peak usage time is {time_str} Sir! You use JARVIS most at that time!"

    except Exception as e:
        return f"Peak hours error Sir! {str(e)}"

# Test
if __name__ == "__main__":
    print("Testing Unsupervised ML...")
    print(find_patterns())
    print(analyze_peak_hours())
    print(get_routine_suggestion())