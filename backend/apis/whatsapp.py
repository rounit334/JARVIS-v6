import pywhatkit as kit
import datetime
import time
import pyautogui
import os
import sys
sys.path.append("E:/JARVIS")

def send_whatsapp_message(phone_number, message):
    try:
        # Get current time
        now = datetime.datetime.now()
        hour = now.hour
        minute = now.minute + 2  # Send after 2 minutes

        # Handle minute overflow
        if minute >= 60:
            minute -= 60
            hour += 1

        # Send message
        kit.sendwhatmsg(
            phone_number,
            message,
            hour,
            minute,
            wait_time=20,
            tab_close=True
        )
        return f"WhatsApp message will be sent in 2 minutes Sir!"

    except Exception as e:
        return f"WhatsApp error Sir! {str(e)}"

def send_whatsapp_now(phone_number, message):
    try:
        import webbrowser
        import urllib.parse
        
        # Open WhatsApp Web with message
        encoded_message = urllib.parse.quote(message)
        url = f"https://web.whatsapp.com/send?phone={phone_number}&text={encoded_message}"
        webbrowser.open(url)
        
        # Wait for WhatsApp to load
        time.sleep(30)
        
        # Press Enter to send!
        pyautogui.press('enter')
        
        time.sleep(3)
        
        # Close tab
        pyautogui.hotkey('ctrl', 'w')
        
        return f"WhatsApp message sent Sir!"

    except Exception as e:
        return f"WhatsApp error Sir! {str(e)}"

def open_whatsapp():
    try:
        kit.open_web()
        return "Opening WhatsApp Web Sir!"
    except Exception as e:
        return f"WhatsApp error Sir! {str(e)}"

# Test
if __name__ == "__main__":
    print("Testing WhatsApp...")
    print("WhatsApp module ready Sir!")