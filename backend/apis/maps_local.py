# backend/apis/maps_local.py
# ATLAS Agent - Maps & Local (Phase 14)

import requests
import webbrowser
from backend.ai.groq_brain import ask_jarvis
from dotenv import load_dotenv

load_dotenv("config/.env")

def find_nearby(place_type, city="Jaipur"):
    try:
        query = requests.utils.quote(f"{place_type} near me {city}")
        webbrowser.open(f"https://www.google.com/maps/search/{query}")
        return f"Opening {place_type} near {city} on maps Sir!"
    except Exception as e:
        return f"Error: {e}"

def find_restaurants(cuisine="", city="Jaipur"):
    try:
        query = requests.utils.quote(f"{cuisine} restaurants near me {city}")
        webbrowser.open(f"https://www.google.com/maps/search/{query}")
        return f"Opening {cuisine} restaurants near {city} Sir!"
    except Exception as e:
        return f"Error: {e}"

def find_atm(city="Jaipur"):
    try:
        query = requests.utils.quote(f"ATM near me {city}")
        webbrowser.open(f"https://www.google.com/maps/search/{query}")
        return f"Opening ATMs near {city} Sir!"
    except Exception as e:
        return f"Error: {e}"

def find_hospital(city="Jaipur"):
    try:
        query = requests.utils.quote(f"hospital near me {city}")
        webbrowser.open(f"https://www.google.com/maps/search/{query}")
        return f"Opening hospitals near {city} Sir!"
    except Exception as e:
        return f"Error: {e}"

def find_petrol_pump(city="Jaipur"):
    try:
        query = requests.utils.quote(f"petrol pump near me {city}")
        webbrowser.open(f"https://www.google.com/maps/search/{query}")
        return f"Opening petrol pumps near {city} Sir!"
    except Exception as e:
        return f"Error: {e}"

def find_hotels(city="Jaipur", budget=""):
    try:
        query = requests.utils.quote(f"{budget} hotels in {city}")
        webbrowser.open(f"https://www.google.com/maps/search/{query}")
        return f"Opening {budget} hotels in {city} Sir!"
    except Exception as e:
        return f"Error: {e}"

def get_directions(source, destination):
    try:
        src = requests.utils.quote(source)
        dst = requests.utils.quote(destination)
        webbrowser.open(f"https://www.google.com/maps/dir/{src}/{dst}")
        return f"Opening directions from {source} to {destination} Sir!"
    except Exception as e:
        return f"Error: {e}"

def calculate_distance(source, destination):
    try:
        prompt = f"What is the approximate distance between {source} and {destination} in India? Give distance in km and approximate travel time by road. Be brief."
        return ask_jarvis(prompt)
    except Exception as e:
        return f"Error: {e}"

def estimate_cab_fare(source, destination):
    try:
        prompt = f"Estimate Ola/Uber cab fare from {source} to {destination} in India. Give approximate price range in INR. Be brief."
        return ask_jarvis(prompt)
    except Exception as e:
        return f"Error: {e}"

def plan_route(stops):
    try:
        query = requests.utils.quote(" to ".join(stops))
        webbrowser.open(f"https://www.google.com/maps/dir/{query}")
        return f"Opening route for {' → '.join(stops)} Sir!"
    except Exception as e:
        return f"Error: {e}"

def find_pharmacy(city="Jaipur"):
    try:
        query = requests.utils.quote(f"pharmacy medical store near me {city}")
        webbrowser.open(f"https://www.google.com/maps/search/{query}")
        return f"Opening pharmacies near {city} Sir!"
    except Exception as e:
        return f"Error: {e}"

def find_place(place, city="Jaipur"):
    try:
        query = requests.utils.quote(f"{place} {city}")
        webbrowser.open(f"https://www.google.com/maps/search/{query}")
        return f"Opening {place} in {city} on maps Sir!"
    except Exception as e:
        return f"Error: {e}"

def handle_maps_command(command):
    cmd = command.lower()

    if any(p in cmd for p in ["nearby restaurant", "restaurant near", "food near", "eat near"]):
        cuisine = cmd.replace("nearby restaurant","").replace("restaurant near me","").replace("food near me","").replace("eat near me","").strip()
        return find_restaurants(cuisine)
    elif any(p in cmd for p in ["nearby atm", "atm near", "find atm"]):
        return find_atm()
    elif any(p in cmd for p in ["nearby hospital", "hospital near", "find hospital"]):
        return find_hospital()
    elif any(p in cmd for p in ["petrol pump", "petrol station", "fuel station"]):
        return find_petrol_pump()
    elif any(p in cmd for p in ["nearby hotel", "hotel near", "find hotel"]):
        budget = ""
        if "cheap" in cmd: budget = "budget"
        elif "luxury" in cmd: budget = "luxury"
        city = cmd.replace("nearby hotel","").replace("hotel near me","").replace("find hotel","").replace("cheap","").replace("luxury","").strip()
        return find_hotels(city or "Jaipur", budget)
    elif any(p in cmd for p in ["directions to", "navigate to", "how to reach", "take me to"]):
        destination = cmd.replace("directions to","").replace("navigate to","").replace("how to reach","").replace("take me to","").strip()
        return get_directions("current location", destination)
    elif any(p in cmd for p in ["distance between", "how far is"]):
        parts = cmd.replace("distance between","").replace("how far is","").strip().split(" and ")
        source = parts[0].strip() if len(parts) > 0 else "Jaipur"
        destination = parts[1].strip() if len(parts) > 1 else "Delhi"
        return calculate_distance(source, destination)
    elif any(p in cmd for p in ["cab fare", "uber fare", "ola fare", "taxi fare"]):
        parts = cmd.replace("cab fare from","").replace("uber fare from","").replace("ola fare from","").replace("taxi fare from","").strip().split(" to ")
        source = parts[0].strip() if len(parts) > 0 else "Jaipur"
        destination = parts[1].strip() if len(parts) > 1 else "Delhi"
        return estimate_cab_fare(source, destination)
    elif any(p in cmd for p in ["nearby pharmacy", "pharmacy near", "medical store near", "medicine shop"]):
        return find_pharmacy()
    elif any(p in cmd for p in ["find on map", "show on map", "open map", "search map"]):
        place = cmd.replace("find on map","").replace("show on map","").replace("open map","").replace("search map","").strip()
        return find_place(place)
    elif any(p in cmd for p in ["nearby", "near me"]):
        place_type = cmd.replace("nearby","").replace("near me","").strip()
        return find_nearby(place_type or "shops")

    return None