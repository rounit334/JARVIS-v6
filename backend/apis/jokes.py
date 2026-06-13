import requests

def get_joke():
    try:
        url = "https://v2.jokeapi.dev/joke/Any?blacklistFlags=nsfw,racist,sexist&type=twopart"
        response = requests.get(url)
        data = response.json()

        if data["type"] == "twopart":
            setup = data["setup"]
            delivery = data["delivery"]
            return f"{setup} ... {delivery}"
        else:
            return data["joke"]

    except Exception as e:
        return f"Joke error Sir! {str(e)}"

def get_programming_joke():
    try:
        url = "https://v2.jokeapi.dev/joke/Programming?type=twopart"
        response = requests.get(url)
        data = response.json()

        if data["type"] == "twopart":
            setup = data["setup"]
            delivery = data["delivery"]
            return f"{setup} ... {delivery}"
        else:
            return data["joke"]

    except Exception as e:
        return f"Joke error Sir! {str(e)}"

# Test
if __name__ == "__main__":
    print("Testing Joke API...")
    print(get_joke())
    print(get_programming_joke())