import requests
import os
import sys
sys.path.append("E:/JARVIS")
from dotenv import load_dotenv
from datetime import datetime

load_dotenv("config/.env")

NOTION_API_KEY = os.getenv("NOTION_API_KEY")
NOTION_VERSION = "2022-06-28"

HEADERS = {
    "Authorization": f"Bearer {NOTION_API_KEY}",
    "Content-Type": "application/json",
    "Notion-Version": NOTION_VERSION
}

def get_all_pages():
    try:
        url = "https://api.notion.com/v1/search"
        data = {
            "filter": {
                "value": "page",
                "property": "object"
            },
            "page_size": 5
        }
        response = requests.post(url, headers=HEADERS, json=data)
        result = response.json()

        if "results" not in result:
            return "Could not get Notion pages Sir!"

        pages = result["results"]
        if not pages:
            return "No pages found in Notion Sir!"

        response_text = f"Found {len(pages)} pages Sir! "
        for page in pages:
            try:
                title = page["properties"]["title"]["title"][0]["text"]["content"]
                response_text += f"{title}. "
            except:
                response_text += "Untitled page. "

        return response_text

    except Exception as e:
        return f"Notion error Sir! {str(e)}"

def create_note(title, content=""):
    try:
        # First find a parent page
        search_url = "https://api.notion.com/v1/search"
        search_response = requests.post(
            search_url,
            headers=HEADERS,
            json={"page_size": 1}
        )
        search_result = search_response.json()

        if not search_result.get("results"):
            return "Please share a Notion page with JARVIS integration first Sir!"

        parent_id = search_result["results"][0]["id"]

        # Create page
        url = "https://api.notion.com/v1/pages"
        data = {
            "parent": {"page_id": parent_id},
            "properties": {
                "title": {
                    "title": [
                        {
                            "text": {
                                "content": title
                            }
                        }
                    ]
                }
            },
            "children": [
                {
                    "object": "block",
                    "type": "paragraph",
                    "paragraph": {
                        "rich_text": [
                            {
                                "type": "text",
                                "text": {
                                    "content": content if content else f"Note created by JARVIS on {datetime.now().strftime('%Y-%m-%d %H:%M')}"
                                }
                            }
                        ]
                    }
                }
            ]
        }

        response = requests.post(url, headers=HEADERS, json=data)
        result = response.json()

        if "id" in result:
            return f"Note '{title}' created in Notion Sir!"
        else:
            return f"Could not create note Sir! {result.get('message', '')}"

    except Exception as e:
        return f"Notion error Sir! {str(e)}"

def search_notion(query):
    try:
        url = "https://api.notion.com/v1/search"
        data = {
            "query": query,
            "page_size": 3
        }
        response = requests.post(url, headers=HEADERS, json=data)
        result = response.json()

        if not result.get("results"):
            return f"Nothing found for {query} in Notion Sir!"

        response_text = f"Found {len(result['results'])} results for {query} Sir! "
        for item in result["results"]:
            try:
                title = item["properties"]["title"]["title"][0]["text"]["content"]
                response_text += f"{title}. "
            except:
                response_text += "Untitled. "

        return response_text

    except Exception as e:
        return f"Notion search error Sir! {str(e)}"

# Test
if __name__ == "__main__":
    print("Testing Notion Integration...")
    print(get_all_pages())