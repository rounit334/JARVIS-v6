import requests
import os
from dotenv import load_dotenv

load_dotenv("config/.env")

CITY = os.getenv("CITY", "Jaipur")

def get_weather(city=None):
    try:
        if not city:
            city = CITY

        url = f"https://wttr.in/{city}?format=j1"
        response = requests.get(url)
        data = response.json()

        temp = data["current_condition"][0]["temp_C"]
        feels_like = data["current_condition"][0]["FeelsLikeC"]
        humidity = data["current_condition"][0]["humidity"]
        description = data["current_condition"][0]["weatherDesc"][0]["value"]
        wind_speed = data["current_condition"][0]["windspeedKmph"]

        return f"Current weather in {city} Sir! Temperature is {temp}°C, feels like {feels_like}°C, {description}, humidity is {humidity}%, wind speed is {wind_speed} km/h!"

    except Exception as e:
        return f"Weather error Sir! {str(e)}"

def get_forecast(city=None):
    try:
        if not city:
            city = CITY

        url = f"https://wttr.in/{city}?format=j1"
        response = requests.get(url)
        data = response.json()

        forecast = f"Here is the 3 day forecast for {city} Sir! "
        for day in data["weather"]:
            date = day["date"]
            max_temp = day["maxtempC"]
            min_temp = day["mintempC"]
            description = day["hourly"][4]["weatherDesc"][0]["value"]
            forecast += f"{date}: High {max_temp}°C, Low {min_temp}°C, {description}. "

        return forecast

    except Exception as e:
        return f"Forecast error Sir! {str(e)}"

# Test
if __name__ == "__main__":
    print("Testing Weather API...")
    print(get_weather("Jaipur"))
    print(get_forecast("Jaipur"))