# backend/apis/social_media.py
# HELIOS Agent - Social Media & Influencer (Phase 13)

import requests
import webbrowser
from backend.ai.groq_brain import ask_jarvis
from dotenv import load_dotenv

load_dotenv("config/.env")

def get_twitter_trends():
    try:
        webbrowser.open("https://twitter.com/explore/tabs/trending")
        return "Opening Twitter trends Sir!"
    except Exception as e:
        return f"Error: {e}"

def get_instagram_trending():
    try:
        webbrowser.open("https://www.instagram.com/explore/")
        return "Opening Instagram trending Sir!"
    except Exception as e:
        return f"Error: {e}"

def get_youtube_trending():
    try:
        webbrowser.open("https://www.youtube.com/feed/trending")
        return "Opening YouTube trending Sir!"
    except Exception as e:
        return f"Error: {e}"

def get_reddit_trending():
    try:
        webbrowser.open("https://www.reddit.com/r/all/top/?t=day")
        return "Opening Reddit trending Sir!"
    except Exception as e:
        return f"Error: {e}"

def get_linkedin_jobs(role="software developer"):
    try:
        query = requests.utils.quote(role)
        webbrowser.open(f"https://www.linkedin.com/jobs/search/?keywords={query}")
        return f"Opening LinkedIn jobs for {role} Sir!"
    except Exception as e:
        return f"Error: {e}"

def generate_content_ideas(topic, platform="instagram"):
    prompt = f"Give 5 creative content ideas for '{topic}' on {platform}. Each idea in one line. No numbering."
    return ask_jarvis(prompt)

def generate_hashtags(topic, count=15):
    prompt = f"Generate {count} trending hashtags for '{topic}' content. Just hashtags, space separated."
    return ask_jarvis(prompt)

def generate_auto_reply(message, tone="friendly"):
    prompt = f"Write a {tone} auto reply to this message: '{message}'. Keep it short and natural."
    return ask_jarvis(prompt)

def check_email_tone(email_text):
    prompt = f"Analyze the tone of this email and suggest improvements:\n{email_text}\nGive brief feedback."
    return ask_jarvis(prompt)

def convert_formal_informal(text, direction="formal"):
    prompt = f"Convert this text to {direction} style:\n{text}\nJust give the converted text, nothing else."
    return ask_jarvis(prompt)

def generate_caption(topic, platform="instagram"):
    prompt = f"Write an engaging {platform} caption for a post about '{topic}'. Include relevant emojis."
    return ask_jarvis(prompt)

def generate_bio(name, profession, style="professional"):
    prompt = f"Write a {style} social media bio for {name} who is a {profession}. Under 150 characters."
    return ask_jarvis(prompt)

def influencer_tips(platform):
    prompt = f"Give 5 practical tips to grow as an influencer on {platform}. One tip per line."
    return ask_jarvis(prompt)

def viral_post_ideas(niche):
    prompt = f"Give 5 viral post ideas for '{niche}' niche. Make them creative and engaging. One per line."
    return ask_jarvis(prompt)

def handle_social_command(command):
    cmd = command.lower()

    if any(p in cmd for p in ["twitter trends", "x trends", "trending on twitter"]):
        return get_twitter_trends()
    elif any(p in cmd for p in ["instagram trending", "trending on instagram", "instagram explore"]):
        return get_instagram_trending()
    elif any(p in cmd for p in ["youtube trending", "trending on youtube", "youtube trends"]):
        return get_youtube_trending()
    elif any(p in cmd for p in ["reddit trending", "trending on reddit", "reddit top"]):
        return get_reddit_trending()
    elif any(p in cmd for p in ["linkedin jobs", "job search", "find jobs"]):
        role = cmd.replace("linkedin jobs for","").replace("find jobs for","").replace("job search for","").replace("linkedin jobs","").replace("find jobs","").replace("job search","").strip()
        return get_linkedin_jobs(role or "software developer")
    elif any(p in cmd for p in ["content ideas", "post ideas for"]):
        parts = cmd.replace("content ideas for","").replace("post ideas for","").strip().split(" on ")
        topic = parts[0].strip()
        platform = parts[1].strip() if len(parts) > 1 else "instagram"
        return generate_content_ideas(topic or "technology", platform)
    elif any(p in cmd for p in ["generate hashtags", "hashtags for", "give hashtags"]):
        topic = cmd.replace("generate hashtags for","").replace("hashtags for","").replace("give hashtags for","").replace("generate hashtags","").replace("give hashtags","").strip()
        return generate_hashtags(topic or "motivation")
    elif any(p in cmd for p in ["auto reply", "reply to this", "reply for"]):
        message = cmd.replace("auto reply to","").replace("reply to this","").replace("reply for","").replace("auto reply","").strip()
        return generate_auto_reply(message or "thanks for reaching out")
    elif any(p in cmd for p in ["check email tone", "email tone", "analyze email"]):
        text = cmd.replace("check email tone","").replace("email tone","").replace("analyze email","").strip()
        return check_email_tone(text or "please review the attached document")
    elif any(p in cmd for p in ["make formal", "convert formal", "formal version"]):
        text = cmd.replace("make formal","").replace("convert formal","").replace("formal version of","").strip()
        return convert_formal_informal(text, "formal")
    elif any(p in cmd for p in ["make informal", "convert informal", "casual version"]):
        text = cmd.replace("make informal","").replace("convert informal","").replace("casual version of","").strip()
        return convert_formal_informal(text, "informal")
    elif any(p in cmd for p in ["write caption", "generate caption", "caption for"]):
        parts = cmd.replace("write caption for","").replace("generate caption for","").replace("caption for","").strip().split(" on ")
        topic = parts[0].strip()
        platform = parts[1].strip() if len(parts) > 1 else "instagram"
        return generate_caption(topic or "travel", platform)
    elif any(p in cmd for p in ["write bio", "generate bio", "social media bio"]):
        topic = cmd.replace("write bio for","").replace("generate bio for","").replace("social media bio for","").strip()
        return generate_bio(topic or "Rounit", "developer")
    elif any(p in cmd for p in ["influencer tips", "grow on", "tips for"]):
        platform = cmd.replace("influencer tips for","").replace("grow on","").replace("tips for","").strip()
        return influencer_tips(platform or "instagram")
    elif any(p in cmd for p in ["viral post", "viral ideas", "viral content"]):
        niche = cmd.replace("viral post ideas for","").replace("viral ideas for","").replace("viral content for","").replace("viral post","").replace("viral ideas","").replace("viral content","").strip()
        return viral_post_ideas(niche or "tech")

    return None