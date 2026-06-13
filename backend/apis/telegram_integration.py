import requests
import os
import sys
sys.path.append("E:/JARVIS")
from dotenv import load_dotenv

load_dotenv("config/.env")

BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

BASE_URL = f"https://api.telegram.org/bot{BOT_TOKEN}"

def send_telegram_message(message, chat_id=None):
    try:
        if not chat_id:
            chat_id = CHAT_ID

        url = f"{BASE_URL}/sendMessage"
        data = {
            "chat_id": chat_id,
            "text": message
        }
        response = requests.post(url, data=data)
        result = response.json()

        if result["ok"]:
            return f"Telegram message sent Sir!"
        else:
            return f"Telegram error Sir! {result['description']}"

    except Exception as e:
        return f"Telegram error Sir! {str(e)}"

def get_latest_messages():
    try:
        url = f"{BASE_URL}/getUpdates"
        response = requests.get(url)
        result = response.json()

        if not result["ok"]:
            return "Could not get messages Sir!"

        updates = result["result"]
        if not updates:
            return "No new messages Sir!"

        # Get last 3 messages
        messages = []
        for update in updates[-3:]:
            if "message" in update:
                msg = update["message"]
                sender = msg["from"].get("first_name", "Unknown")
                text = msg.get("text", "")
                messages.append(f"From {sender}: {text}")

        if messages:
            return "Recent Telegram messages Sir! " + ". ".join(messages)
        else:
            return "No text messages found Sir!"

    except Exception as e:
        return f"Telegram error Sir! {str(e)}"

def send_jarvis_status():
    try:
        message = "🤖 JARVIS is online and operational Sir!"
        return send_telegram_message(message)
    except Exception as e:
        return f"Telegram error Sir! {str(e)}"

# Test
if __name__ == "__main__":
    print("Testing Telegram...")
    print(send_telegram_message("Hello Sir! JARVIS Telegram is connected!"))
    print(get_latest_messages())