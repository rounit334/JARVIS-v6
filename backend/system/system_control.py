import os
import subprocess
import psutil
import datetime
import webbrowser
from dotenv import load_dotenv

load_dotenv("config/.env")

def get_time():
    time = datetime.datetime.now().strftime("%I:%M %p")
    return f"It is {time} Sir!"

def get_date():
    date = datetime.datetime.now().strftime("%A, %B %d %Y")
    return f"Today is {date} Sir!"

def open_website(url):
    webbrowser.open(url)
    return f"Opening {url} Sir!"

def open_app(app_name):
    try:
        apps = {
            "notepad": "notepad.exe",
            "calculator": "calc.exe",
            "paint": "mspaint.exe",
            "chrome": "chrome.exe",
            "file explorer": "explorer.exe",
            "task manager": "taskmgr.exe",
            "vs code": "code",
        }
        if app_name.lower() in apps:
            subprocess.Popen(apps[app_name.lower()])
            return f"Opening {app_name} Sir!"
        else:
            return f"App {app_name} not found Sir!"
    except Exception as e:
        return f"Could not open {app_name} Sir! {str(e)}"

def get_battery():
    battery = psutil.sensors_battery()
    if battery:
        percent = battery.percent
        charging = "charging" if battery.power_plugged else "not charging"
        return f"Battery is at {percent}% and {charging} Sir!"
    return "Could not get battery info Sir!"

def get_cpu_usage():
    cpu = psutil.cpu_percent(interval=1)
    return f"CPU usage is at {cpu}% Sir!"

def get_ram_usage():
    ram = psutil.virtual_memory()
    percent = ram.percent
    available = round(ram.available / (1024**3), 2)
    return f"RAM usage is at {percent}% with {available}GB available Sir!"

def shutdown():
    os.system("shutdown /s /t 5")
    return "Shutting down in 5 seconds Sir!"

def restart():
    os.system("shutdown /r /t 5")
    return "Restarting in 5 seconds Sir!"

def sleep():
    os.system("rundll32.exe powrprof.dll,SetSuspendState 0,1,0")
    return "Going to sleep Sir!"

# Test
if __name__ == "__main__":
    print(get_time())
    print(get_date())
    print(get_battery())
    print(get_cpu_usage())
    print(get_ram_usage())

import pyautogui
import subprocess
import psutil

def close_app(app_name):
    try:
        app_name = app_name.lower()
        
        process_names = {
            "chrome": "chrome.exe",
            "youtube": "chrome.exe",
            "notepad": "notepad.exe",
            "calculator": "calc.exe",
            "paint": "mspaint.exe",
            "spotify": "Spotify.exe",
            "vs code": "Code.exe",
            "file explorer": "explorer.exe",
            "edge": "msedge.exe",
            "firefox": "firefox.exe",
            "vlc": "vlc.exe",
            "word": "WINWORD.EXE",
            "excel": "EXCEL.EXE",
        }

        if app_name in process_names:
            process = process_names[app_name]
            subprocess.run(['taskkill', '/F', '/IM', process], 
                         capture_output=True)
            return f"Closing {app_name} Sir!"
        else:
            # Try to find and kill by name
            for proc in psutil.process_iter(['name']):
                if app_name in proc.info['name'].lower():
                    proc.kill()
                    return f"Closed {app_name} Sir!"
            return f"Could not find {app_name} Sir!"

    except Exception as e:
        return f"Close error Sir! {str(e)}"

def close_current_window():
    try:
        pyautogui.hotkey('alt', 'f4')
        return "Closing current window Sir!"
    except Exception as e:
        return f"Close error Sir! {str(e)}"

def close_current_tab():
    try:
        pyautogui.hotkey('ctrl', 'w')
        return "Closing current tab Sir!"
    except Exception as e:
        return f"Close error Sir! {str(e)}"

def minimize_window():
    try:
        pyautogui.hotkey('win', 'down')
        return "Window minimized Sir!"
    except Exception as e:
        return f"Minimize error Sir! {str(e)}"

def maximize_window():
    try:
        pyautogui.hotkey('win', 'up')
        return "Window maximized Sir!"
    except Exception as e:
        return f"Maximize error Sir! {str(e)}"

def open_and_search(app, query):
    try:
        import webbrowser
        import urllib.parse

        search_urls = {
            "youtube": f"https://www.youtube.com/results?search_query={urllib.parse.quote(query)}",
            "google": f"https://www.google.com/search?q={urllib.parse.quote(query)}",
            "instagram": f"https://www.instagram.com/explore/tags/{urllib.parse.quote(query)}",
            "twitter": f"https://twitter.com/search?q={urllib.parse.quote(query)}",
            "amazon": f"https://www.amazon.in/s?k={urllib.parse.quote(query)}",
            "flipkart": f"https://www.flipkart.com/search?q={urllib.parse.quote(query)}",
            "netflix": f"https://www.netflix.com/search?q={urllib.parse.quote(query)}",
            "spotify": f"https://open.spotify.com/search/{urllib.parse.quote(query)}",
            "github": f"https://github.com/search?q={urllib.parse.quote(query)}",
            "wikipedia": f"https://en.wikipedia.org/wiki/{urllib.parse.quote(query)}",
            "maps": f"https://www.google.com/maps/search/{urllib.parse.quote(query)}",
        }

        if app.lower() in search_urls:
            webbrowser.open(search_urls[app.lower()])
            return f"Searching {query} on {app} Sir!"
        else:
            webbrowser.open(f"https://www.google.com/search?q={urllib.parse.quote(query)}")
            return f"Searching {query} on Google Sir!"

    except Exception as e:
        return f"Search error Sir! {str(e)}"
    
def wifi_on():
    try:
        subprocess.run(['netsh', 'interface', 'set', 'interface', 'Wi-Fi', 'enabled'],
                      capture_output=True)
        return "WiFi turned on Sir!"
    except Exception as e:
        return f"WiFi error Sir! {str(e)}"

def wifi_off():
    try:
        subprocess.run(['netsh', 'interface', 'set', 'interface', 'Wi-Fi', 'disabled'],
                      capture_output=True)
        return "WiFi turned off Sir!"
    except Exception as e:
        return f"WiFi error Sir! {str(e)}"

def get_wifi_status():
    try:
        result = subprocess.run(['netsh', 'interface', 'show', 'interface', 'Wi-Fi'],
                               capture_output=True, text=True)
        if "Enabled" in result.stdout:
            return "WiFi is currently enabled Sir!"
        else:
            return "WiFi is currently disabled Sir!"
    except Exception as e:
        return f"WiFi status error Sir! {str(e)}"

def bluetooth_on():
    try:
        subprocess.run(['powershell', '-command',
                       'Start-Service bthserv'],
                      capture_output=True)
        return "Bluetooth turned on Sir!"
    except Exception as e:
        return f"Bluetooth error Sir! {str(e)}"

def bluetooth_off():
    try:
        subprocess.run(['powershell', '-command',
                       'Stop-Service bthserv'],
                      capture_output=True)
        return "Bluetooth turned off Sir!"
    except Exception as e:
        return f"Bluetooth error Sir! {str(e)}"

def get_battery_status():
    try:
        import psutil
        battery = psutil.sensors_battery()
        if battery:
            percent = battery.percent
            charging = "charging" if battery.power_plugged else "not charging"
            time_left = ""
            if battery.secsleft > 0 and not battery.power_plugged:
                hours = battery.secsleft // 3600
                mins = (battery.secsleft % 3600) // 60
                time_left = f" Time remaining: {hours}h {mins}m"
            return f"Battery is at {percent}% and {charging} Sir!{time_left}"
        return "Could not get battery status Sir!"
    except Exception as e:
        return f"Battery error Sir! {str(e)}"

def optimize_battery():
    try:
        subprocess.run(['powercfg', '/setactive',
                       'a1841308-3541-4fab-bc81-f71556f20b4a'],
                      capture_output=True)
        return "Battery saver mode activated Sir!"
    except Exception as e:
        return f"Battery optimization error Sir! {str(e)}"

def get_clipboard():
    try:
        import pyperclip
        text = pyperclip.paste()
        if text:
            return f"Clipboard contains Sir! {text[:200]}"
        return "Clipboard is empty Sir!"
    except Exception as e:
        return f"Clipboard error Sir! {str(e)}"

def set_clipboard(text):
    try:
        import pyperclip
        pyperclip.copy(text)
        return f"Copied to clipboard Sir!"
    except Exception as e:
        return f"Clipboard error Sir! {str(e)}"
    
def start_screen_recording():
    try:
        import threading
        import cv2
        import numpy as np
        import pyautogui

        # Get screen size
        screen_size = pyautogui.size()
        fourcc = cv2.VideoWriter_fourcc(*"XVID")
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        output_path = f"E:/JARVIS/screenshots/recording_{timestamp}.avi"

        out = cv2.VideoWriter(output_path, fourcc, 10.0, screen_size)

        # Save output object globally
        import builtins
        builtins.jarvis_recording = out
        builtins.jarvis_is_recording = True

        def record():
            while getattr(builtins, 'jarvis_is_recording', False):
                img = pyautogui.screenshot()
                frame = np.array(img)
                frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                out.write(frame)

        record_thread = threading.Thread(target=record, daemon=True)
        record_thread.start()

        return f"Screen recording started Sir! Saving to {output_path}"

    except Exception as e:
        return f"Recording error Sir! {str(e)}"

def stop_screen_recording():
    try:
        import builtins
        builtins.jarvis_is_recording = False
        if hasattr(builtins, 'jarvis_recording'):
            builtins.jarvis_recording.release()
        return "Screen recording stopped and saved Sir!"
    except Exception as e:
        return f"Stop recording error Sir! {str(e)}"

def set_dark_mode():
    try:
        subprocess.run(['reg', 'add',
                       'HKCU\\SOFTWARE\\Microsoft\\Windows\\CurrentVersion\\Themes\\Personalize',
                       '/v', 'AppsUseLightTheme', '/t', 'REG_DWORD', '/d', '0', '/f'],
                      capture_output=True)
        return "Dark mode activated Sir! 🌙"
    except Exception as e:
        return f"Dark mode error Sir! {str(e)}"

def set_light_mode():
    try:
        subprocess.run(['reg', 'add',
                       'HKCU\\SOFTWARE\\Microsoft\\Windows\\CurrentVersion\\Themes\\Personalize',
                       '/v', 'AppsUseLightTheme', '/t', 'REG_DWORD', '/d', '1', '/f'],
                      capture_output=True)
        return "Light mode activated Sir! ☀️"
    except Exception as e:
        return f"Light mode error Sir! {str(e)}"

def auto_dark_light_mode():
    try:
        hour = datetime.datetime.now().hour
        if 6 <= hour < 18:
            return set_light_mode()
        else:
            return set_dark_mode()
    except Exception as e:
        return f"Auto mode error Sir! {str(e)}"
    
def press_key(key):
    try:
        pyautogui.press(key)
        return f"Pressed {key} Sir!"
    except Exception as e:
        return f"Key press error Sir! {str(e)}"

def hotkey(*keys):
    try:
        pyautogui.hotkey(*keys)
        return f"Pressed {'+'.join(keys)} Sir!"
    except Exception as e:
        return f"Hotkey error Sir! {str(e)}"

def scroll_up():
    try:
        pyautogui.scroll(5)
        return "Scrolled up Sir!"
    except Exception as e:
        return f"Scroll error Sir! {str(e)}"

def scroll_down():
    try:
        pyautogui.scroll(-5)
        return "Scrolled down Sir!"
    except Exception as e:
        return f"Scroll error Sir! {str(e)}"

def copy_text():
    try:
        pyautogui.hotkey('ctrl', 'c')
        return "Text copied Sir!"
    except Exception as e:
        return f"Copy error Sir! {str(e)}"

def paste_text():
    try:
        pyautogui.hotkey('ctrl', 'v')
        return "Text pasted Sir!"
    except Exception as e:
        return f"Paste error Sir! {str(e)}"

def select_all():
    try:
        pyautogui.hotkey('ctrl', 'a')
        return "All selected Sir!"
    except Exception as e:
        return f"Select error Sir! {str(e)}"

def undo():
    try:
        pyautogui.hotkey('ctrl', 'z')
        return "Undone Sir!"
    except Exception as e:
        return f"Undo error Sir! {str(e)}"

def redo():
    try:
        pyautogui.hotkey('ctrl', 'y')
        return "Redone Sir!"
    except Exception as e:
        return f"Redo error Sir! {str(e)}"

def lock_screen():
    try:
        subprocess.run(['rundll32.exe', 'user32.dll,LockWorkStation'])
        return "Screen locked Sir!"
    except Exception as e:
        return f"Lock error Sir! {str(e)}"
    
def switch_window():
    try:
        pyautogui.hotkey('alt', 'tab')
        return "Switched window Sir!"
    except Exception as e:
        return f"Window switch error Sir! {str(e)}"

def show_all_windows():
    try:
        pyautogui.hotkey('win', 'tab')
        return "Showing all windows Sir!"
    except Exception as e:
        return f"Window view error Sir! {str(e)}"

def snap_window_left():
    try:
        pyautogui.hotkey('win', 'left')
        return "Window snapped to left Sir!"
    except Exception as e:
        return f"Snap error Sir! {str(e)}"

def snap_window_right():
    try:
        pyautogui.hotkey('win', 'right')
        return "Window snapped to right Sir!"
    except Exception as e:
        return f"Snap error Sir! {str(e)}"

def show_desktop():
    try:
        pyautogui.hotkey('win', 'd')
        return "Showing desktop Sir!"
    except Exception as e:
        return f"Desktop error Sir! {str(e)}"

def new_virtual_desktop():
    try:
        pyautogui.hotkey('win', 'ctrl', 'd')
        return "New virtual desktop created Sir!"
    except Exception as e:
        return f"Virtual desktop error Sir! {str(e)}"

def switch_virtual_desktop_right():
    try:
        pyautogui.hotkey('win', 'ctrl', 'right')
        return "Switched to next virtual desktop Sir!"
    except Exception as e:
        return f"Virtual desktop error Sir! {str(e)}"

def switch_virtual_desktop_left():
    try:
        pyautogui.hotkey('win', 'ctrl', 'left')
        return "Switched to previous virtual desktop Sir!"
    except Exception as e:
        return f"Virtual desktop error Sir! {str(e)}"
    
def smart_open(app_name):
    try:
        app_name = app_name.lower().strip()

        # All websites — no app launching
        websites = {
            "youtube":      "https://www.youtube.com",
            "spotify":      "https://open.spotify.com",
            "whatsapp":     "https://web.whatsapp.com",
            "telegram":     "https://web.telegram.org",
            "instagram":    "https://www.instagram.com",
            "twitter":      "https://www.twitter.com",
            "x":            "https://www.twitter.com",
            "discord":      "https://discord.com/app",
            "netflix":      "https://www.netflix.com",
            "copilot":      "https://copilot.microsoft.com",
            "github":       "https://www.github.com",
            "gmail":        "https://mail.google.com",
            "google":       "https://www.google.com",
            "linkedin":     "https://www.linkedin.com",
            "reddit":       "https://www.reddit.com",
            "amazon":       "https://www.amazon.in",
            "flipkart":     "https://www.flipkart.com",
            "hotstar":      "https://www.hotstar.com",
            "prime":        "https://www.primevideo.com",
            "maps":         "https://maps.google.com",
            "drive":        "https://drive.google.com",
            "meet":         "https://meet.google.com",
            "zoom":         "https://zoom.us",
            "chatgpt":      "https://chat.openai.com",
            "claude":       "https://claude.ai",
        }

        # Local apps only — no websites
        local_apps = {
            "notepad":        "notepad.exe",
            "calculator":     "calc.exe",
            "paint":          "mspaint.exe",
            "file explorer":  "explorer.exe",
            "task manager":   "taskmgr.exe",
            "vs code":        "code",
            "chrome":         "chrome.exe",
            "edge":           "msedge.exe",
        }

        if app_name in websites:
            webbrowser.open(websites[app_name])
            return f"Opening {app_name} Sir!"
        elif app_name in local_apps:
            subprocess.Popen([local_apps[app_name]])
            return f"Opening {app_name} Sir!"
        else:
            # Fallback — Google search
            webbrowser.open(f"https://www.google.com/search?q={app_name}")
            return f"Searching {app_name} online Sir!"

    except Exception as e:
        return f"Smart open error Sir! {str(e)}"

        # Fallback to web
        webbrowser.open(f"https://www.google.com/search?q={app_name}")
        return f"Could not find {app_name} app Sir! Searching online!"

    except Exception as e:
        return f"Smart open error Sir! {str(e)}"