import requests
import os
from dotenv import load_dotenv

load_dotenv("config/.env")

def get_crypto_price(coin="bitcoin"):
    try:
        url = f"https://api.coingecko.com/api/v3/simple/price?ids={coin}&vs_currencies=usd,inr"
        response = requests.get(url)
        data = response.json()

        if coin in data:
            usd_price = data[coin]["usd"]
            inr_price = data[coin]["inr"]
            return f"{coin.capitalize()} price is ${usd_price} USD or ₹{inr_price} INR Sir!"
        else:
            return f"Could not find {coin} price Sir!"

    except Exception as e:
        return f"Crypto error Sir! {str(e)}"

def get_multiple_crypto():
    try:
        url = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin,ethereum,dogecoin,ripple&vs_currencies=usd,inr"
        response = requests.get(url)
        data = response.json()

        result = "Here are the current crypto prices Sir! "
        coins = {
            "bitcoin": "Bitcoin",
            "ethereum": "Ethereum",
            "dogecoin": "Dogecoin",
            "ripple": "Ripple"
        }

        for coin_id, coin_name in coins.items():
            if coin_id in data:
                usd = data[coin_id]["usd"]
                inr = data[coin_id]["inr"]
                result += f"{coin_name}: ${usd} USD or ₹{inr} INR. "

        return result

    except Exception as e:
        return f"Crypto error Sir! {str(e)}"

def get_exchange_rate(from_currency="USD", to_currency="INR"):
    try:
        url = f"https://open.er-api.com/v6/latest/{from_currency}"
        response = requests.get(url)
        data = response.json()

        if data["result"] == "success":
            rate = data["rates"][to_currency]
            return f"1 {from_currency} is equal to {rate} {to_currency} Sir!"
        else:
            return f"Could not get exchange rate Sir!"

    except Exception as e:
        return f"Exchange rate error Sir! {str(e)}"

# Test
if __name__ == "__main__":
    print("Testing Finance API...")
    print(get_crypto_price("bitcoin"))
    print(get_multiple_crypto())
    print(get_exchange_rate("USD", "INR"))