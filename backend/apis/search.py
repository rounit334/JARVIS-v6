from duckduckgo_search import DDGS
import os

def search_web(query):
    try:
        with DDGS() as ddgs:
            results = list(ddgs.text(query, max_results=3))

            if not results:
                return f"No results found for {query} Sir!"

            response = f"Here is what I found for {query} Sir! "
            for i, result in enumerate(results, 1):
                title = result["title"]
                body = result["body"][:150]
                response += f"Result {i}: {title}. {body}. "

            return response

    except Exception as e:
        return f"Search error Sir! {str(e)}"

def search_images(query):
    try:
        with DDGS() as ddgs:
            results = list(ddgs.images(query, max_results=3))

            if not results:
                return f"No images found for {query} Sir!"

            response = f"Found {len(results)} images for {query} Sir! "
            for i, result in enumerate(results, 1):
                url = result["url"]
                response += f"Image {i}: {url}. "

            return response

    except Exception as e:
        return f"Image search error Sir! {str(e)}"

# Test
if __name__ == "__main__":
    print("Testing DuckDuckGo Search...")
    print(search_web("latest AI news"))