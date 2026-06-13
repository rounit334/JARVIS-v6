import requests
import os
from dotenv import load_dotenv

load_dotenv("config/.env")

WOLFRAM_API_KEY = os.getenv("WOLFRAM_API_KEY")

def ask_wolfram(query):
    try:
        url = f"http://api.wolframalpha.com/v1/spoken?i={query}&appid={WOLFRAM_API_KEY}"
        response = requests.get(url)

        if response.status_code == 200:
            return f"{response.text} Sir!"
        else:
            return f"Could not find answer for {query} Sir!"

    except Exception as e:
        return f"Wolfram error Sir! {str(e)}"

# Test
if __name__ == "__main__":
    print("Testing WolframAlpha...")
    print(ask_wolfram("What is the speed of light?"))
    print(ask_wolfram("What is 25 percent of 1500?"))
    print(ask_wolfram("Convert 100 kilometers to miles?"))