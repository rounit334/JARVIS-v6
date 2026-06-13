import PIL.ImageGrab as ImageGrab
import os
import datetime

# Save screenshots here
SCREENSHOT_DIR = "E:/JARVIS/screenshots"

# Create folder if not exists
os.makedirs(SCREENSHOT_DIR, exist_ok=True)

def take_screenshot():
    try:
        # Get current time for filename
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"screenshot_{timestamp}.png"
        filepath = os.path.join(SCREENSHOT_DIR, filename)

        # Take screenshot
        screenshot = ImageGrab.grab()
        screenshot.save(filepath)

        return f"Screenshot saved as {filename} Sir!"

    except Exception as e:
        return f"Screenshot error Sir! {str(e)}"

def take_screenshot_and_open():
    try:
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"screenshot_{timestamp}.png"
        filepath = os.path.join(SCREENSHOT_DIR, filename)

        screenshot = ImageGrab.grab()
        screenshot.save(filepath)

        # Open the screenshot
        os.startfile(filepath)

        return f"Screenshot taken and opened Sir!"

    except Exception as e:
        return f"Screenshot error Sir! {str(e)}"

def get_last_screenshot():
    try:
        files = os.listdir(SCREENSHOT_DIR)
        screenshots = [f for f in files if f.endswith('.png')]

        if not screenshots:
            return "No screenshots found Sir!"

        # Get latest screenshot
        latest = max(screenshots)
        filepath = os.path.join(SCREENSHOT_DIR, latest)
        os.startfile(filepath)

        return f"Opening latest screenshot Sir!"

    except Exception as e:
        return f"Screenshot error Sir! {str(e)}"

def list_screenshots():
    try:
        files = os.listdir(SCREENSHOT_DIR)
        screenshots = [f for f in files if f.endswith('.png')]

        if not screenshots:
            return "No screenshots found Sir!"

        return f"You have {len(screenshots)} screenshots Sir!"

    except Exception as e:
        return f"Screenshot error Sir! {str(e)}"

# Test
if __name__ == "__main__":
    print("Testing Screenshot...")
    print(take_screenshot())
    print(list_screenshots())