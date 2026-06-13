import schedule
import time
import threading
import os
from datetime import datetime
from dotenv import load_dotenv
import sys
sys.path.append("E:/JARVIS")
from backend.database.database import save_reminder, get_reminders

load_dotenv("config/.env")

def remind(task, speak_func):
    speak_func(f"Reminder Sir! {task}")

def set_reminder(task, reminder_time, speak_func):
    try:
        # Save to database
        save_reminder(task, reminder_time)

        # Schedule reminder
        schedule.every().day.at(reminder_time).do(
            remind, task=task, speak_func=speak_func
        )

        return f"Reminder set for {reminder_time} Sir! I will remind you about {task}!"

    except Exception as e:
        return f"Reminder error Sir! {str(e)}"

def check_reminders(speak_func):
    try:
        reminders = get_reminders()
        if not reminders:
            return "No pending reminders Sir!"

        response = f"You have {len(reminders)} pending reminders Sir! "
        for reminder in reminders:
            task = reminder[1]
            time = reminder[2]
            response += f"{task} at {time}. "

        return response

    except Exception as e:
        return f"Reminder error Sir! {str(e)}"

def run_scheduler():
    while True:
        schedule.run_pending()
        time.sleep(1)

def start_scheduler():
    scheduler_thread = threading.Thread(
        target=run_scheduler,
        daemon=True
    )
    scheduler_thread.start()

# Test
if __name__ == "__main__":
    print("Testing Reminders...")
    print("Reminder system ready Sir!")