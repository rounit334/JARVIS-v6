# backend/apis/creative_writing.py
# ULTRON Agent - Creative Writing (Phase 11)

from backend.ai.groq_brain import ask_jarvis

def write_song_lyrics(topic, genre="pop"):
    prompt = f"Write creative song lyrics about '{topic}' in {genre} style. 2 verses and chorus only."
    return ask_jarvis(prompt)

def write_poem(topic, style="free verse"):
    prompt = f"Write a beautiful {style} poem about '{topic}'. Keep it under 12 lines."
    return ask_jarvis(prompt)

def write_story(topic, length="short"):
    prompt = f"Write a creative {length} story about '{topic}'. Make it engaging and vivid."
    return ask_jarvis(prompt)

def write_essay(topic):
    prompt = f"Write a well-structured short essay about '{topic}'. Introduction, 2 body paragraphs, conclusion."
    return ask_jarvis(prompt)

def creative_writing_assistant(request):
    prompt = f"Help with this creative writing request: '{request}'. Be creative and detailed."
    return ask_jarvis(prompt)

def continue_story(story_so_far):
    prompt = f"Continue this story naturally in the same style and tone:\n{story_so_far}\n\nContinue:"
    return ask_jarvis(prompt)

def write_dialogue(characters, scenario):
    prompt = f"Write a realistic dialogue between {characters} in this scenario: {scenario}. Make it natural."
    return ask_jarvis(prompt)

def rewrite_text(text, style):
    prompt = f"Rewrite this text in a {style} style, keeping the same meaning:\n{text}"
    return ask_jarvis(prompt)

def generate_writing_prompt():
    prompt = "Give me one unique and interesting creative writing prompt. Just the prompt, nothing else."
    return ask_jarvis(prompt)

def write_script(topic, scene_count=3):
    prompt = f"Write a short script about '{topic}' with {scene_count} scenes. Include character names and dialogue."
    return ask_jarvis(prompt)

def handle_creative_command(command):
    cmd = command.lower()

    if any(p in cmd for p in ["write song", "song lyrics", "write lyrics"]):
        topic = cmd.replace("write song about","").replace("write lyrics about","").replace("song lyrics about","").replace("write song","").replace("song lyrics","").replace("write lyrics","").strip()
        return write_song_lyrics(topic or "life")

    elif any(p in cmd for p in ["write poem", "poem about", "write a poem"]):
        topic = cmd.replace("write poem about","").replace("poem about","").replace("write a poem about","").replace("write poem","").replace("write a poem","").strip()
        return write_poem(topic or "nature")

    elif any(p in cmd for p in ["write story", "tell story", "story about", "write a story"]):
        topic = cmd.replace("write story about","").replace("tell story about","").replace("story about","").replace("write a story about","").replace("write story","").replace("write a story","").strip()
        return write_story(topic or "adventure")

    elif any(p in cmd for p in ["write essay", "essay about", "write an essay"]):
        topic = cmd.replace("write essay about","").replace("essay about","").replace("write an essay about","").replace("write essay","").replace("write an essay","").strip()
        return write_essay(topic or "technology")

    elif any(p in cmd for p in ["continue story", "continue this story"]):
        story = cmd.replace("continue story","").replace("continue this story","").strip()
        return continue_story(story or "Once upon a time")

    elif any(p in cmd for p in ["write dialogue", "dialogue between"]):
        return write_dialogue("two characters", cmd)

    elif any(p in cmd for p in ["rewrite", "rewrite this"]):
        parts = cmd.replace("rewrite","").strip().split(" in ")
        text = parts[0].strip()
        style = parts[1].strip() if len(parts) > 1 else "professional"
        return rewrite_text(text, style)

    elif any(p in cmd for p in ["writing prompt", "give me a prompt", "creative prompt"]):
        return generate_writing_prompt()

    elif any(p in cmd for p in ["write script", "script about"]):
        topic = cmd.replace("write script about","").replace("script about","").replace("write script","").strip()
        return write_script(topic or "friendship")

    elif any(p in cmd for p in ["help me write", "creative writing", "write something"]):
        return creative_writing_assistant(cmd)

    return None