# backend/apis/developer_tools.py
# JONATHAN Agent - Developer Advanced (Phase 19)

import webbrowser
import json
import os
import requests
from backend.ai.groq_brain import ask_jarvis

SNIPPETS_FILE = "config/code_snippets.json"

# ── GitHub Integration ───────────────────────────────────────
def open_github(username="rounitraj334"):
    # Opens GitHub profile or repo in browser
    try:
        webbrowser.open(f"https://github.com/{username}")
        return f"Opening GitHub profile for {username} Sir!"
    except Exception as e:
        return f"Error: {e}"

def search_github(query):
    # Searches GitHub repositories for given query
    try:
        url = f"https://github.com/search?q={requests.utils.quote(query)}&type=repositories"
        webbrowser.open(url)
        return f"Searching GitHub for '{query}' Sir!"
    except Exception as e:
        return f"Error: {e}"

# ── Stack Overflow Search ────────────────────────────────────
def search_stackoverflow(query):
    # Searches Stack Overflow for error or question
    try:
        url = f"https://stackoverflow.com/search?q={requests.utils.quote(query)}"
        webbrowser.open(url)
        return f"Searching Stack Overflow for '{query}' Sir!"
    except Exception as e:
        return f"Error: {e}"

# ── NPM Package Finder ───────────────────────────────────────
def find_npm_package(package):
    # Opens NPM page for given package name
    try:
        webbrowser.open(f"https://www.npmjs.com/package/{package}")
        return f"Opening NPM page for '{package}' Sir!"
    except Exception as e:
        return f"Error: {e}"

# ── PyPI Package Finder ──────────────────────────────────────
def find_pypi_package(package):
    # Opens PyPI page and fetches basic info for given Python package
    try:
        response = requests.get(f"https://pypi.org/pypi/{package}/json", timeout=10)
        if response.status_code == 200:
            data = response.json()
            info = data["info"]
            version = info.get("version", "unknown")
            summary = info.get("summary", "No description")
            webbrowser.open(f"https://pypi.org/project/{package}/")
            return f"Package: {package} v{version}\n{summary}\nOpened PyPI page Sir!"
        webbrowser.open(f"https://pypi.org/search/?q={package}")
        return f"Searching PyPI for '{package}' Sir!"
    except Exception as e:
        return f"Error: {e}"

# ── Code Snippet Manager ─────────────────────────────────────
def load_snippets():
    # Loads saved code snippets from file
    try:
        if os.path.exists(SNIPPETS_FILE):
            with open(SNIPPETS_FILE, "r") as f:
                return json.load(f)
        return {}
    except:
        return {}

def save_snippet(name, code, language="python"):
    # Saves a code snippet with name and language tag
    try:
        snippets = load_snippets()
        snippets[name.lower()] = {"code": code, "language": language}
        os.makedirs("config", exist_ok=True)
        with open(SNIPPETS_FILE, "w") as f:
            json.dump(snippets, f, indent=2)
        return f"Snippet '{name}' saved Sir!"
    except Exception as e:
        return f"Error: {e}"

def get_snippet(name):
    # Retrieves saved code snippet by name
    try:
        snippets = load_snippets()
        snippet = snippets.get(name.lower())
        if snippet:
            return f"[{snippet['language']}] {name}:\n{snippet['code']}"
        return f"No snippet found for '{name}' Sir!"
    except Exception as e:
        return f"Error: {e}"

def list_snippets():
    # Lists all saved code snippet names
    try:
        snippets = load_snippets()
        if not snippets:
            return "No snippets saved Sir!"
        names = list(snippets.keys())
        return f"Saved snippets: {', '.join(names)} Sir!"
    except Exception as e:
        return f"Error: {e}"

# ── Error Code Explainer ─────────────────────────────────────
def explain_error(error):
    # Explains what an error means and how to fix it simply
    prompt = f"Explain this error and how to fix it simply: '{error}'. Format: Cause: ... Fix: ... Example: ..."
    return ask_jarvis(prompt)

# ── Algorithm Visualizer ─────────────────────────────────────
def visualize_algorithm(algorithm):
    # Opens visual animation of algorithm on VisuAlgo
    try:
        algo_map = {
            "bubble sort": "sorting",
            "merge sort": "sorting",
            "quick sort": "sorting",
            "binary search": "bst",
            "linked list": "list",
            "stack": "list",
            "queue": "list",
            "graph": "graphds",
            "dijkstra": "sssp",
            "bfs": "graphtraversal",
            "dfs": "graphtraversal",
        }
        page = algo_map.get(algorithm.lower(), "sorting")
        webbrowser.open(f"https://visualgo.net/en/{page}")
        prompt = f"Briefly explain the {algorithm} algorithm in 3 lines. Time complexity included."
        explanation = ask_jarvis(prompt)
        return f"Opening {algorithm} visualization Sir!\n{explanation}"
    except Exception as e:
        return f"Error: {e}"

# ── Time Complexity Checker ──────────────────────────────────
def check_time_complexity(algorithm):
    # Explains Big O time and space complexity of given algorithm
    prompt = f"What is the time and space complexity of {algorithm}? Format: Time: O(...) best/avg/worst | Space: O(...) | Brief explanation."
    return ask_jarvis(prompt)

# ── Deploy Reminder ──────────────────────────────────────────
def get_deploy_checklist(platform="general"):
    # Shows deployment checklist before going live
    prompt = f"Give a {platform} deployment checklist. 8-10 items. Format as numbered list. Be practical."
    return ask_jarvis(prompt)

# ── Git Commands Helper ──────────────────────────────────────
def get_git_help(action):
    # Explains git command for given action in simple terms
    prompt = f"What is the git command for '{action}'? Give the exact command and brief explanation. Format: Command: git ... | Explanation: ..."
    return ask_jarvis(prompt)

# ── Docker Commands ──────────────────────────────────────────
def get_docker_help(action):
    # Explains docker command for given action
    prompt = f"What is the docker command for '{action}'? Give exact command and brief explanation. Format: Command: docker ... | Explanation: ..."
    return ask_jarvis(prompt)

# ── Regex Helper ─────────────────────────────────────────────
def get_regex_help(pattern_description):
    # Generates regex pattern for given description
    prompt = f"Write a regex pattern for: '{pattern_description}'. Format: Pattern: ... | Explanation: ... | Example: ..."
    return ask_jarvis(prompt)

# ── Command Handler ──────────────────────────────────────────
def handle_developer_command(command):
    cmd = command.lower()

    if any(p in cmd for p in ["open github", "my github", "github profile"]):
        username = cmd.replace("open github","").replace("my github","").replace("github profile","").strip()
        return open_github(username or "rounitraj334")
    elif any(p in cmd for p in ["search github", "find on github", "github search"]):
        query = cmd.replace("search github for","").replace("find on github","").replace("github search","").strip()
        return search_github(query or "python projects")
    elif any(p in cmd for p in ["stack overflow", "search stackoverflow", "stackoverflow"]):
        query = cmd.replace("search stackoverflow for","").replace("stack overflow","").replace("stackoverflow","").strip()
        return search_stackoverflow(query or "python error")
    elif any(p in cmd for p in ["npm package", "find npm", "install npm"]):
        package = cmd.replace("npm package","").replace("find npm","").replace("install npm","").strip()
        return find_npm_package(package or "react")
    elif any(p in cmd for p in ["pypi package", "find pypi", "python package info"]):
        package = cmd.replace("pypi package","").replace("find pypi","").replace("python package info","").strip()
        return find_pypi_package(package or "requests")
    elif any(p in cmd for p in ["save snippet", "save code", "add snippet"]):
        parts = cmd.replace("save snippet","").replace("save code","").replace("add snippet","").strip().split(":")
        name = parts[0].strip() if len(parts) > 0 else "snippet"
        code = parts[1].strip() if len(parts) > 1 else "# code here"
        return save_snippet(name, code)
    elif any(p in cmd for p in ["get snippet", "show snippet", "retrieve snippet"]):
        name = cmd.replace("get snippet","").replace("show snippet","").replace("retrieve snippet","").strip()
        return get_snippet(name or "snippet")
    elif any(p in cmd for p in ["list snippets", "show snippets", "my snippets"]):
        return list_snippets()
    elif any(p in cmd for p in ["explain error", "what is this error", "error means", "fix this error"]):
        error = cmd.replace("explain error","").replace("what is this error","").replace("error means","").replace("fix this error","").strip()
        return explain_error(error or "undefined is not a function")
    elif any(p in cmd for p in ["visualize algorithm", "show algorithm", "algorithm animation"]):
        algo = cmd.replace("visualize algorithm","").replace("show algorithm","").replace("algorithm animation","").strip()
        return visualize_algorithm(algo or "bubble sort")
    elif any(p in cmd for p in ["time complexity", "big o", "complexity of"]):
        algo = cmd.replace("time complexity of","").replace("big o of","").replace("complexity of","").replace("time complexity","").strip()
        return check_time_complexity(algo or "bubble sort")
    elif any(p in cmd for p in ["deploy checklist", "deployment checklist", "before deploy"]):
        platform = cmd.replace("deploy checklist for","").replace("deployment checklist for","").replace("before deploy","").strip()
        return get_deploy_checklist(platform or "general")
    elif any(p in cmd for p in ["git command", "how to git", "git help"]):
        action = cmd.replace("git command for","").replace("how to git","").replace("git help for","").strip()
        return get_git_help(action or "push changes")
    elif any(p in cmd for p in ["docker command", "how to docker", "docker help"]):
        action = cmd.replace("docker command for","").replace("how to docker","").replace("docker help for","").strip()
        return get_docker_help(action or "run container")
    elif any(p in cmd for p in ["regex for", "regular expression", "regex pattern"]):
        pattern = cmd.replace("regex for","").replace("regular expression for","").replace("regex pattern for","").strip()
        return get_regex_help(pattern or "email validation")

    return None