import requests
import os
import sys
sys.path.append("E:/JARVIS")
from backend.ai.groq_brain import ask_jarvis
from dotenv import load_dotenv
from datetime import datetime

load_dotenv("config/.env")

def get_gold_silver_price():
    try:
        # Using free metals API
        url = "https://api.metals.live/v1/spot/gold,silver"
        response = requests.get(url, timeout=5)
        data = response.json()

        gold_usd = data[0].get("gold", 0)
        silver_usd = data[1].get("silver", 0)

        # Convert to INR (approximate)
        usd_to_inr = 83.5
        gold_per_gram = round((gold_usd / 31.1035) * usd_to_inr, 2)
        silver_per_gram = round((silver_usd / 31.1035) * usd_to_inr, 2)
        gold_per_10g = round(gold_per_gram * 10, 2)

        return f"Current metal prices Sir! Gold: ₹{gold_per_10g} per 10 grams, Silver: ₹{silver_per_gram} per gram!"

    except Exception as e:
        return ask_jarvis("What are today's gold and silver prices in India? Give approximate values!")

def get_petrol_price():
    try:
        return ask_jarvis("What is the current petrol and diesel price in Jaipur Rajasthan India today? Give approximate values!")
    except Exception as e:
        return f"Petrol price error Sir! {str(e)}"

def get_aqi():
    try:
        # Using WAQI API free tier
        url = "https://api.waqi.info/feed/jaipur/?token=demo"
        response = requests.get(url, timeout=5)
        data = response.json()

        if data["status"] == "ok":
            aqi = data["data"]["aqi"]
            city = "Jaipur"

            if aqi <= 50:
                quality = "Good 😊"
            elif aqi <= 100:
                quality = "Moderate 😐"
            elif aqi <= 150:
                quality = "Unhealthy for sensitive groups 😷"
            elif aqi <= 200:
                quality = "Unhealthy 😷"
            elif aqi <= 300:
                quality = "Very Unhealthy 🚨"
            else:
                quality = "Hazardous ☠️"

            return f"Air Quality in {city} Sir! AQI: {aqi} - {quality}"
        else:
            return ask_jarvis("What is the current air quality in Jaipur India? Give AQI info!")

    except Exception as e:
        return ask_jarvis("What is the current air quality index in Jaipur India?")

def get_train_status(train_number):
    try:
        return ask_jarvis(f"Give information about Indian train number {train_number}! Include route and timing!")
    except Exception as e:
        return f"Train status error Sir! {str(e)}"

def get_bollywood_news():
    try:
        from backend.apis.news import get_custom_news
        return get_custom_news("Bollywood")
    except Exception as e:
        return f"Bollywood news error Sir! {str(e)}"

def get_local_news_jaipur():
    try:
        from backend.apis.news import get_custom_news
        return get_custom_news("Jaipur Rajasthan")
    except Exception as e:
        return f"Local news error Sir! {str(e)}"

def get_hindu_calendar():
    try:
        now = datetime.now()
        return ask_jarvis(f"What is today's Hindu calendar date, tithi and nakshatra for {now.strftime('%B %d %Y')}? Be concise!")
    except Exception as e:
        return f"Calendar error Sir! {str(e)}"

def get_festival_info():
    try:
        now = datetime.now()
        return ask_jarvis(f"What Hindu festivals are coming up in {now.strftime('%B %Y')}? List next 3 festivals with dates! Be concise!")
    except Exception as e:
        return f"Festival error Sir! {str(e)}"

def get_upi_tips():
    try:
        return ask_jarvis("Give 5 important UPI payment safety tips for Indians! Be concise!")
    except Exception as e:
        return f"UPI tips error Sir! {str(e)}"

def get_indian_stock_market():
    try:
        return ask_jarvis("What is the current status of Indian stock market? Give Sensex and Nifty levels! Be concise!")
    except Exception as e:
        return f"Stock market error Sir! {str(e)}"

# Test
if __name__ == "__main__":
    print("Testing India Specific APIs...")
    print(get_gold_silver_price())
    print(get_aqi())
    print(get_festival_info())