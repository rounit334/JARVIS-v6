import requests
import os
from dotenv import load_dotenv

load_dotenv("config/.env")

NASA_API_KEY = os.getenv("NASA_API_KEY")

def get_astronomy_picture():
    try:
        url = f"https://api.nasa.gov/planetary/apod?api_key={NASA_API_KEY}"
        response = requests.get(url)
        data = response.json()

        title = data["title"]
        explanation = data["explanation"][:200]
        date = data["date"]

        return f"NASA Astronomy Picture of the day Sir! Date: {date}. Title: {title}. {explanation}"

    except Exception as e:
        return f"NASA error Sir! {str(e)}"

def get_near_earth_objects():
    try:
        import datetime
        today = datetime.datetime.now().strftime("%Y-%m-%d")
        url = f"https://api.nasa.gov/neo/rest/v1/feed?start_date={today}&end_date={today}&api_key={NASA_API_KEY}"
        response = requests.get(url)
        data = response.json()

        count = data["element_count"]
        return f"There are {count} near earth objects detected today Sir!"

    except Exception as e:
        return f"NEO error Sir! {str(e)}"

# Test
if __name__ == "__main__":
    print("Testing NASA API...")
    print(get_astronomy_picture())
    print(get_near_earth_objects())