import wikipedia
import os

def search_wikipedia(query):
    try:
        # Set language to English
        wikipedia.set_lang("en")

        # Search first
        search_results = wikipedia.search(query)

        if not search_results:
            return f"No results found for {query} Sir!"

        # Get summary of first result
        result = wikipedia.summary(search_results[0], sentences=3, auto_suggest=False)
        return f"According to Wikipedia Sir! {result}"

    except wikipedia.exceptions.DisambiguationError as e:
        try:
            result = wikipedia.summary(e.options[0], sentences=3, auto_suggest=False)
            return f"According to Wikipedia Sir! {result}"
        except:
            return f"Multiple results found Sir! Please be more specific!"

    except wikipedia.exceptions.PageError:
        return f"No Wikipedia page found for {query} Sir!"

    except Exception as e:
        return f"Wikipedia error Sir! {str(e)}"

# Test
if __name__ == "__main__":
    print("Testing Wikipedia...")
    print(search_wikipedia("Artificial Intelligence"))
    print(search_wikipedia("Elon Musk"))