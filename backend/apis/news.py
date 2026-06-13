import requests
import os
from dotenv import load_dotenv

load_dotenv("config/.env")

NEWS_API_KEY = os.getenv("NEWS_API_KEY")

# Country codes mapping
COUNTRY_CODES = {
    "india": "in",
    "usa": "us",
    "america": "us",
    "uk": "gb",
    "britain": "gb",
    "england": "gb",
    "australia": "au",
    "canada": "ca",
    "germany": "de",
    "france": "fr",
    "japan": "jp",
    "china": "cn",
    "russia": "ru",
    "brazil": "br",
    "pakistan": "pk",
    "bangladesh": "bd",
    "nepal": "np",
    "sri lanka": "lk",
    "uae": "ae",
    "dubai": "ae",
    "singapore": "sg",
    "italy": "it",
    "spain": "es",
    "mexico": "mx",
    "argentina": "ar",
    "south africa": "za",
    "nigeria": "ng",
    "kenya": "ke",
    "egypt": "eg",
    "israel": "il",
    "turkey": "tr",
    "indonesia": "id",
    "malaysia": "my",
    "thailand": "th",
    "philippines": "ph",
    "south korea": "kr",
    "korea": "kr",
    "new zealand": "nz",
    "sweden": "se",
    "norway": "no",
    "denmark": "dk",
    "netherlands": "nl",
    "belgium": "be",
    "switzerland": "ch",
    "austria": "at",
    "poland": "pl",
    "ukraine": "ua",
    "portugal": "pt",
    "greece": "gr",
    "czech": "cz",
    "hungary": "hu",
    "romania": "ro",
    "bulgaria": "bg",
    "croatia": "hr",
    "slovakia": "sk",
    "slovenia": "si",
}

def get_news(category="general", country=None, query=None):
    try:
        # If specific query
        if query:
            url = f"https://newsapi.org/v2/everything?q={query}&language=en&apiKey={NEWS_API_KEY}&pageSize=5&sortBy=publishedAt"
        # If country specific
        elif country:
            country_code = COUNTRY_CODES.get(country.lower(), "us")
            url = f"https://newsapi.org/v2/top-headlines?country={country_code}&category={category}&apiKey={NEWS_API_KEY}&pageSize=5"
        # Default global news
        else:
            url = f"https://newsapi.org/v2/top-headlines?language=en&category={category}&apiKey={NEWS_API_KEY}&pageSize=5"

        response = requests.get(url)
        data = response.json()

        if data["status"] == "ok":
            articles = data["articles"]
            if not articles:
                # Fallback to query search
                url = f"https://newsapi.org/v2/everything?q={country}&language=en&apiKey={NEWS_API_KEY}&pageSize=5&sortBy=publishedAt"
                response = requests.get(url)
                data = response.json()
                articles = data["articles"]

            if not articles:
                return "No news found Sir!"

            news = f"Here are the top {len(articles)} headlines Sir! "
            for i, article in enumerate(articles, 1):
                title = article["title"]
                news += f"Number {i}: {title}. "
            return news
        else:
            return f"Could not get news Sir!"

    except Exception as e:
        return f"News error Sir! {str(e)}"

def get_country_news(command):
    # Detect country from command
    for country in COUNTRY_CODES:
        if country in command.lower():
            return get_news(country=country)
    return get_news()

def get_tech_news():
    return get_news(category="technology")

def get_sports_news():
    return get_news(category="sports")

def get_business_news():
    return get_news(category="business")

def get_custom_news(topic):
    return get_news(query=topic)

# Test
if __name__ == "__main__":
    print("Testing News API...")
    print(get_country_news("india news"))
    print(get_country_news("usa news"))
    print(get_country_news("uk news"))