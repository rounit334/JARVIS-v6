import os
import sys
sys.path.append("E:/JARVIS")
import sqlite3
import datetime
import psutil
import numpy as np
from dotenv import load_dotenv

load_dotenv("config/.env")

DB_PATH = "E:/JARVIS/logs/jarvis.db"

def get_daily_usage():
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("""
            SELECT DATE(timestamp) as date,
            COUNT(*) as count
            FROM conversations
            GROUP BY DATE(timestamp)
            ORDER BY date DESC
            LIMIT 30
        """)
        rows = cursor.fetchall()
        conn.close()
        return rows
    except Exception as e:
        return []

def detect_usage_anomaly():
    try:
        data = get_daily_usage()
        if len(data) < 3:
            return None

        counts = [row[1] for row in data]
        mean = np.mean(counts)
        std = np.std(counts)

        # Today's usage
        today_count = counts[0] if counts else 0

        # Check if today is anomalous
        if std > 0:
            z_score = (today_count - mean) / std
            if z_score > 2:
                return f"Sir! You have been unusually active today! {today_count} interactions compared to your average of {int(mean)}!"
            elif z_score < -2:
                return f"Sir! You have been unusually quiet today! Only {today_count} interactions compared to your average of {int(mean)}!"

        return None

    except Exception as e:
        return None

def detect_system_anomaly():
    try:
        alerts = []

        # Check CPU
        cpu = psutil.cpu_percent(interval=1)
        if cpu > 90:
            alerts.append(f"CPU is critically high at {cpu}%!")

        # Check RAM
        ram = psutil.virtual_memory().percent
        if ram > 95:
            alerts.append(f"RAM is critically high at {ram}%!")

        # Check Battery
        battery = psutil.sensors_battery()
        if battery:
            if battery.percent < 10 and not battery.power_plugged:
                alerts.append(f"Battery is critically low at {battery.percent}%!")

        if alerts:
            return "Warning Sir! " + " ".join(alerts)
        return None

    except Exception as e:
        return None

def run_anomaly_check():
    try:
        alerts = []

        usage_anomaly = detect_usage_anomaly()
        if usage_anomaly:
            alerts.append(usage_anomaly)

        system_anomaly = detect_system_anomaly()
        if system_anomaly:
            alerts.append(system_anomaly)

        if alerts:
            return " Also ".join(alerts)
        return "All systems normal Sir! No anomalies detected!"

    except Exception as e:
        return f"Anomaly detection error Sir! {str(e)}"

# Test
if __name__ == "__main__":
    print("Testing Anomaly Detection...")
    print(run_anomaly_check())