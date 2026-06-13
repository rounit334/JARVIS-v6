from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import webbrowser
import subprocess
import webbrowser
import os
import sys
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.requests import Request
from fastapi.responses import HTMLResponse
from backend.apis.news import get_news, get_tech_news, get_sports_news, get_business_news, get_custom_news, get_country_news
from backend.apis.wolfram import ask_wolfram
sys.path.append("E:/JARVIS")
import gc
gc.enable()

# noqa
import warnings
warnings.filterwarnings("ignore")
from backend.apis.advanced_learning import handle_learning_command

from backend.ai.groq_brain import ask_jarvis, clear_memory
from backend.apis.weather import get_weather, get_forecast
from backend.apis.news import get_news, get_tech_news, get_sports_news
from backend.apis.nasa import get_astronomy_picture, get_near_earth_objects
from backend.apis.jokes import get_joke, get_programming_joke
from backend.apis.finance import get_crypto_price, get_multiple_crypto, get_exchange_rate
from backend.apis.wikipedia_search import search_wikipedia
from backend.apis.search import search_web
from backend.database.database import create_database, save_conversation, get_conversations
from backend.apis.volume_brightness import (
    volume_up, volume_down, mute_volume, 
    unmute_volume, get_volume,
    brightness_up, brightness_down, 
    set_brightness, get_brightness
)
from backend.system.system_control import (
    get_time, get_date, get_battery,
    get_cpu_usage, get_ram_usage,
    open_website, open_app,
    shutdown, restart, sleep
)
from backend.system.system_control import (
    get_time, get_date, get_battery,
    get_cpu_usage, get_ram_usage,
    open_website, open_app,
    shutdown, restart, sleep,
    close_app, close_current_window,
    close_current_tab, minimize_window,
    maximize_window
)
from backend.apis.youtube_music import (
    play_on_youtube, play_youtube_music,
    search_youtube, open_youtube,
    open_youtube_music
)
from backend.apis.screenshot import (
    take_screenshot,
    take_screenshot_and_open,
    get_last_screenshot,
    list_screenshots
)
from backend.apis.sentiment import (
    analyze_sentiment,
    get_mood_response,
    check_mood
)
from backend.apis.gmail_integration import (
    get_unread_emails,
    get_latest_email,
    check_email_count
)
from backend.apis.google_calendar import (
    get_today_events,
    get_upcoming_events,
    get_tomorrow_events
)
from backend.apis.whatsapp import (
    send_whatsapp_message,
    send_whatsapp_now,
    open_whatsapp
)
from backend.apis.telegram_integration import (
    send_telegram_message,
    get_latest_messages,
    send_jarvis_status
)
from backend.apis.google_drive import (
    list_recent_files,
    search_file,
    get_storage_info
)
from backend.apis.notion_integration import (
    get_all_pages,
    create_note,
    search_notion
)
from backend.apis.document_reader import (
    summarize_pdf,
    extract_key_points,
    read_text_file
)
from backend.apis.translator import (
    translate_text,
    detect_and_translate,
    get_supported_languages
)
from backend.ml.supervised_learning import (
    train_model,
    predict_next_command,
    get_usage_stats
)
from backend.ml.unsupervised_learning import (
    find_patterns,
    get_routine_suggestion,
    analyze_peak_hours
)
from backend.ml.predictive_commands import (
    get_proactive_suggestion,
    get_morning_briefing_suggestion,
    predict_by_time
)
from backend.ml.anomaly_detection import (
    run_anomaly_check,
    detect_system_anomaly,
    detect_usage_anomaly
)
from backend.system.system_control import (
    get_time, get_date, get_battery,
    get_cpu_usage, get_ram_usage,
    open_website, open_app,
    shutdown, restart, sleep,
    close_app, close_current_window,
    close_current_tab, minimize_window,
    maximize_window, open_and_search
)
from backend.ml.reinforcement_learning import (
    positive_feedback,
    negative_feedback,
    get_rl_stats,
    init_rl_table
)
from backend.ai.nlu import (
    detect_intent,
    understand_command
)
from backend.apis.trivia import (
    get_trivia_question,
    check_answer,
    get_quiz_score,
    reset_quiz,
    get_bollywood_question,
    get_cricket_question
)

# Initialize FastAPI
app = FastAPI(
    title="JARVIS API",
    description="Just A Rather Very Intelligent System",
    version="1.0.0"
)
from backend.apis.sports import (
    get_cricket_score,
    get_ipl_score,
    get_football_score,
    get_sports_news,
    get_match_schedule
)
from backend.apis.india_specific import (
    get_gold_silver_price,
    get_petrol_price,
    get_aqi,
    get_train_status,
    get_bollywood_news,
    get_local_news_jaipur,
    get_hindu_calendar,
    get_festival_info,
    get_upi_tips,
    get_indian_stock_market
)
from backend.apis.file_manager import (
    find_file,
    create_folder,
    list_files,
    get_disk_space,
    clean_temp_files,
    open_file
)
from backend.system.system_control import (
    get_time, get_date, get_battery,
    get_cpu_usage, get_ram_usage,
    open_website, open_app,
    shutdown, restart, sleep,
    close_app, close_current_window,
    close_current_tab, minimize_window,
    maximize_window, open_and_search,
    wifi_on, wifi_off, get_wifi_status,
    bluetooth_on, bluetooth_off,
    get_battery_status, optimize_battery,
    get_clipboard, set_clipboard
)
from backend.system.system_control import (
    get_time, get_date, get_battery,
    get_cpu_usage, get_ram_usage,
    open_website, open_app,
    shutdown, restart, sleep,
    close_app, close_current_window,
    close_current_tab, minimize_window,
    maximize_window, open_and_search,
    wifi_on, wifi_off, get_wifi_status,
    bluetooth_on, bluetooth_off,
    get_battery_status, optimize_battery,
    get_clipboard, set_clipboard,
    start_screen_recording,
    stop_screen_recording,
    set_dark_mode, set_light_mode,
    auto_dark_light_mode
)
from backend.system.system_control import (
    get_time, get_date, get_battery,
    get_cpu_usage, get_ram_usage,
    open_website, open_app,
    shutdown, restart, sleep,
    close_app, close_current_window,
    close_current_tab, minimize_window,
    maximize_window, open_and_search,
    wifi_on, wifi_off, get_wifi_status,
    bluetooth_on, bluetooth_off,
    get_battery_status, optimize_battery,
    get_clipboard, set_clipboard,
    start_screen_recording,
    stop_screen_recording,
    set_dark_mode, set_light_mode,
    auto_dark_light_mode,
    press_key, hotkey, scroll_up,
    scroll_down, copy_text, paste_text,
    select_all, undo, redo, lock_screen,
    switch_window, show_all_windows,
    snap_window_left, snap_window_right,
    show_desktop, new_virtual_desktop,
    switch_virtual_desktop_right,
    switch_virtual_desktop_left,
    smart_open
)
from backend.apis.camera_vision import handle_vision_command, take_photo, generate_image
from backend.apis.security import handle_security_command, start_intruder_detection, stop_intruder_detection, enable_privacy_mode, disable_privacy_mode
from backend.apis.creative_writing import handle_creative_command
from backend.apis.advanced_music import handle_music_command
from backend.apis.social_media import handle_social_command
from backend.apis.maps_local import handle_maps_command
from backend.apis.fitness import handle_fitness_command
from backend.apis.smart_alerts import handle_alerts_command
from backend.apis.knowledge import handle_knowledge_command
from backend.apis.developer_tools import handle_developer_command
from backend.apis.daily_intelligence import handle_kronos_command, start_auto_scheduler, track_topic
from backend.apis.gaming import handle_gaming_command
from backend.apis.gamification import handle_gamification_command, auto_award
from backend.apis.agents_system import handle_agents_command, get_current_agent, log_agent_activity, activate_agent, deactivate_agent
import datetime
from backend.apis.voice_recognition import handle_voice_auth_command

from collections import deque
agent_message_queue = deque()

# Add near top
jarvis_awake = False

@app.get("/api/status")
async def get_status():
    return {"awake": jarvis_awake}

@app.post("/api/set-awake")
async def set_awake(data: dict):
    global jarvis_awake
    jarvis_awake = data.get("awake", False)
    return {"ok": True}

def push_agent_message(agent, message):
    agent_message_queue.append({"agent": agent, "message": message})

@app.get("/api/agent-message")
async def get_agent_message():
    if agent_message_queue:
        msg = agent_message_queue.popleft()
        return {"agent": msg["agent"], "message": msg["message"]}
    return {"agent": None, "message": None}

# Mount static files
app.mount("/static", StaticFiles(directory="frontend/static"), name="static")

# Templates
templates = Jinja2Templates(directory="frontend/templates")

# Allow frontend to connect
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize database
create_database()

# Request model
class CommandRequest(BaseModel):
    command: str

# Routes
@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html"
    )

@app.on_event("startup")
async def startup_event():
    start_auto_scheduler()
    push_agent_message("JARVIS", "All systems online Sir. Neural interface active.")

@app.get("/api/vision/{action}")
async def vision_action(action: str, prompt: str = ""):
    from backend.apis.camera_vision import (
        take_photo, scan_qr_code, read_text_from_image,
        detect_faces, detect_hand_gesture, scan_business_card,
        scan_document_to_pdf, generate_image
    )
    actions = {
        "photo": lambda: take_photo()[1],
        "qr": scan_qr_code,
        "ocr": read_text_from_image,
        "faces": detect_faces,
        "gesture": detect_hand_gesture,
        "business_card": scan_business_card,
        "scan_doc": scan_document_to_pdf,
        "generate": lambda: generate_image(prompt or "futuristic AI"),
    }
    fn = actions.get(action)
    if fn:
        return {"result": fn()}
    return {"result": "Unknown vision action"}

# System Stats endpoint
@app.get("/api/system")
async def get_system_stats():
    import psutil
    cpu = psutil.cpu_percent(interval=1)
    ram = psutil.virtual_memory().percent
    battery = psutil.sensors_battery()
    bat = battery.percent if battery else 0
    return {"cpu": cpu, "ram": ram, "battery": bat}

# Crypto endpoint
@app.get("/api/crypto")
async def get_crypto_prices():
    try:
        import requests
        url = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin,ethereum,dogecoin&vs_currencies=usd"
        r = requests.get(url, timeout=10)
        data = r.json()
        return {
            "BTC": data["bitcoin"]["usd"],
            "ETH": data["ethereum"]["usd"],
            "DOGE": data["dogecoin"]["usd"]
        }
    except:
        return {"BTC": "—", "ETH": "—", "DOGE": "—"}
    

@app.post("/api/agent-message-push")
async def push_agent_message_endpoint(data: dict):
    push_agent_message(data.get("agent", "JARVIS"), data.get("message", ""))
    return {"ok": True}


# Add at TOP of process_command function in main_api.py
from backend.apis.gamification import auto_award
badge_notification = auto_award()
if badge_notification:
    print(f"NIKE: {badge_notification}")

@app.post("/command")
def process_command(request: CommandRequest):
    command = request.command.lower()
    response = ""

    # Time & Date - Very Specific
    if command.strip() in ["time", "what time", "current time"] or "what time is it" in command or "what is the time" in command:
        response = get_time()
    elif command.strip() in ["date", "what date", "current date"] or "what is the date" in command or "today's date" in command:
        response = get_date()

    # Battery & System
    elif "battery" in command and any(w in command for w in ["how much", "check", "what is", "status", "level"]):
        response = get_battery()
    elif "cpu" in command and any(w in command for w in ["how much", "check", "usage", "status"]):
        response = get_cpu_usage()
    elif "ram" in command and any(w in command for w in ["how much", "check", "usage", "status"]):
        response = get_ram_usage()

    # Volume
    elif any(phrase in command for phrase in ["volume up", "increase volume", "turn up volume", "increase the volume", "turn up the volume"]):
        response = volume_up()
    elif any(phrase in command for phrase in ["volume down", "decrease volume", "turn down volume", "decrease the volume", "lower the volume"]):
        response = volume_down()
    elif "unmute" in command:
        response = unmute_volume()
    elif command.strip() == "mute" or "mute the" in command or "mute volume" in command:
        response = mute_volume()

    # Brightness
    elif any(phrase in command for phrase in ["brightness up", "increase brightness", "increase the brightness", "turn up brightness"]):
        response = brightness_up()
    elif any(phrase in command for phrase in ["brightness down", "decrease brightness", "decrease the brightness", "lower brightness"]):
        response = brightness_down()

    # Weather
    elif "weather" in command:
        city = None
        words = command.replace("weather", "").replace("in", "").replace("of", "").replace("what is the", "").replace("how is the", "").strip()
        if words:
            city = words
        response = get_weather(city)
    elif "forecast" in command:
        city = None
        words = command.replace("forecast", "").replace("in", "").replace("of", "").strip()
        if words:
            city = words
        response = get_forecast(city)

    # News
    elif any(phrase in command for phrase in ["happening in the world", "world news", "latest news", "current news"]):
        response = get_news()
    elif any(phrase in command for phrase in ["happening in india", "india today", "india news"]):
        response = get_custom_news("india today")
    elif "tech news" in command or "technology news" in command:
        response = get_tech_news()
    elif "sports news" in command:
        response = get_sports_news()
    elif "business news" in command:
        response = get_business_news()
    elif "news about" in command:
        topic = command.replace("news about", "").strip()
        response = get_custom_news(topic)
    elif "news on" in command:
        topic = command.replace("news on", "").strip()
        response = get_custom_news(topic)
    elif "update on" in command:
        topic = command.replace("update on", "").strip()
        response = get_custom_news(topic)
    elif "latest" in command and "news" in command:
        topic = command.replace("latest", "").replace("news", "").strip()
        response = get_custom_news(topic)
    elif "news" in command:
        topic = command.replace("news", "").strip()
        if topic and len(topic) > 3:
            response = get_custom_news(topic)
        else:
            response = get_country_news(command)

    # NASA
    elif any(phrase in command for phrase in ["nasa picture", "astronomy picture", "space picture", "nasa photo", "picture of the day"]):
        response = get_astronomy_picture()
    elif any(phrase in command for phrase in ["near earth", "asteroids today", "space objects"]):
        response = get_near_earth_objects()

    # Jokes
    elif "programming joke" in command or "coding joke" in command:
        response = get_programming_joke()
    elif any(phrase in command for phrase in ["tell me a joke", "make me laugh", "say a joke", "give me a joke"]):
        response = get_joke()

    # Gamification (NIKE) 🏆 - Phase 22
    elif any(phrase in command for phrase in ["my stats", "jarvis stats", "my score", "show stats"]):
        from backend.apis.gamification import get_leaderboard
        response = get_leaderboard()
    elif any(phrase in command for phrase in ["my badges", "show badges", "earned badges"]):
        from backend.apis.gamification import show_badges
        response = show_badges()
    elif any(phrase in command for phrase in ["daily challenge", "today challenge", "my challenge"]):
        from backend.apis.gamification import get_daily_challenge
        response = get_daily_challenge()
    elif any(phrase in command for phrase in ["complete challenge", "challenge done", "finished challenge"]):
        from backend.apis.gamification import complete_challenge
        response = complete_challenge()
    elif any(phrase in command for phrase in ["my streak", "streak info", "how many days"]):
        from backend.apis.gamification import get_streak_info
        response = get_streak_info()
    elif any(phrase in command for phrase in ["my level", "what level", "level info", "show level"]):
        from backend.apis.gamification import get_level_info
        response = get_level_info()
    elif any(phrase in command for phrase in ["leaderboard", "my rank", "ranking"]):
        from backend.apis.gamification import get_leaderboard
        response = get_leaderboard()

    # Voice Recognition 🎙️ - Phase 24
    elif any(phrase in command for phrase in ["enroll my voice", "register my voice", "setup voice auth"]):
        from backend.apis.voice_recognition import enroll_voice
        response = enroll_voice()
    elif any(phrase in command for phrase in ["allow guest", "guest mode on", "enable guest", "jarvis allow guest"]):
        from backend.apis.voice_recognition import enable_guest_mode
        duration = next((int(w) for w in command.split() if w.isdigit()), 30)
        response = enable_guest_mode(duration)
    elif any(phrase in command for phrase in ["disable guest", "guest mode off", "remove guest"]):
        from backend.apis.voice_recognition import disable_guest_mode
        response = disable_guest_mode()
    elif any(phrase in command for phrase in ["enable voice auth", "turn on voice auth", "secure jarvis"]):
        from backend.apis.voice_recognition import enable_voice_auth
        response = enable_voice_auth()
    elif any(phrase in command for phrase in ["disable voice auth", "turn off voice auth"]):
        from backend.apis.voice_recognition import disable_voice_auth
        response = disable_voice_auth()
    elif any(phrase in command for phrase in ["voice status", "voice auth status", "who can use jarvis"]):
        from backend.apis.voice_recognition import get_voice_status
        response = get_voice_status()

    # Daily Intelligence (KRONOS) 🧠 - Phase 20
    elif any(phrase in command for phrase in ["write diary", "diary entry", "add diary"]):
        from backend.apis.daily_intelligence import write_diary_entry
        entry = command.lower().replace("write diary","").replace("diary entry","").replace("add diary","").strip()
        response = write_diary_entry(entry or None)
    elif any(phrase in command for phrase in ["read diary", "show diary", "my diary"]):
        from backend.apis.daily_intelligence import read_diary
        response = read_diary()
    elif any(phrase in command for phrase in ["my mood", "predict mood", "analyze my mood"]):
        from backend.apis.daily_intelligence import predict_mood
        text = command.lower().replace("my mood","").replace("predict mood","").replace("analyze my mood","").strip()
        response = predict_mood(text or command)
    elif any(phrase in command for phrase in ["personalized joke", "joke for me"]):
        from backend.apis.daily_intelligence import get_personalized_joke
        response = get_personalized_joke()
    elif any(phrase in command for phrase in ["remember date", "important date", "save date"]):
        from backend.apis.daily_intelligence import remember_date
        parts = command.lower().replace("remember date","").replace("important date","").replace("save date","").strip().split(" on ")
        event = parts[0].strip()
        date = parts[1].strip() if len(parts) > 1 else datetime.datetime.now().strftime("%d-%m-%Y")
        response = remember_date(event, date)
    elif any(phrase in command for phrase in ["recall date", "when is", "date of"]):
        from backend.apis.daily_intelligence import recall_date
        event = command.lower().replace("recall date for","").replace("when is","").replace("date of","").strip()
        response = recall_date(event)
    elif any(phrase in command for phrase in ["list dates", "important dates", "all dates"]):
        from backend.apis.daily_intelligence import list_important_dates
        response = list_important_dates()
    elif any(phrase in command for phrase in ["suggest learning", "what should i learn", "learning suggestion"]):
        from backend.apis.daily_intelligence import suggest_learning
        response = suggest_learning()
    elif any(phrase in command for phrase in ["top topics", "my topics", "what do i talk about"]):
        from backend.apis.daily_intelligence import get_top_topics
        response = get_top_topics()
    elif any(phrase in command for phrase in ["day summary", "today summary", "end of day"]):
        from backend.apis.daily_intelligence import generate_day_summary
        response = generate_day_summary()
    elif any(phrase in command for phrase in ["weekly report", "this week report", "week summary"]):
        from backend.apis.daily_intelligence import generate_weekly_report
        response = generate_weekly_report()
    elif any(phrase in command for phrase in ["monthly report", "this month report", "month summary"]):
        from backend.apis.daily_intelligence import generate_monthly_report
        response = generate_monthly_report()
    elif any(phrase in command for phrase in ["personalized news", "news for me", "my news feed"]):
        from backend.apis.daily_intelligence import get_personalized_news
        response = get_personalized_news()

    # Gaming Advanced 🎮 - Phase 21
    elif any(phrase in command for phrase in ["game walkthrough", "walkthrough for", "how to complete"]):
        from backend.apis.gaming import find_walkthrough
        game = command.lower().replace("game walkthrough for","").replace("walkthrough for","").replace("how to complete","").strip()
        response = find_walkthrough(game or "gta 5")
    elif any(phrase in command for phrase in ["cheat codes", "cheats for", "game cheats"]):
        from backend.apis.gaming import find_cheat_codes
        parts = command.lower().replace("cheat codes for","").replace("cheats for","").strip().split(" on ")
        game = parts[0].strip()
        platform = parts[1].strip() if len(parts) > 1 else "PC"
        response = find_cheat_codes(game or "gta 5", platform)
    elif any(phrase in command for phrase in ["optimize gaming", "gaming setup", "improve gaming performance"]):
        from backend.apis.gaming import optimize_gaming_setup
        response = optimize_gaming_setup()
    elif any(phrase in command for phrase in ["boost fps", "increase fps", "fps tips", "low fps"]):
        from backend.apis.gaming import boost_fps
        game = command.lower().replace("boost fps for","").replace("increase fps for","").replace("fps tips for","").replace("boost fps","").replace("increase fps","").strip()
        response = boost_fps(game or "general")
    elif any(phrase in command for phrase in ["gaming news", "game news", "latest games"]):
        from backend.apis.gaming import get_gaming_news
        response = get_gaming_news()
    elif any(phrase in command for phrase in ["esports scores", "esports results", "tournament scores"]):
        from backend.apis.gaming import get_esports_scores
        response = get_esports_scores()
    elif any(phrase in command for phrase in ["steam games", "recommend game", "game recommendation"]):
        from backend.apis.gaming import get_steam_recommendations
        genre = command.lower().replace("steam games for","").replace("recommend game for","").replace("game recommendation for","").replace("steam games","").replace("recommend game","").strip()
        response = get_steam_recommendations(genre or "action")
    elif any(phrase in command for phrase in ["bgmi tips", "bgmi tricks", "pubg tips"]):
        from backend.apis.gaming import get_bgmi_tips
        topic = command.lower().replace("bgmi tips for","").replace("bgmi tricks for","").replace("bgmi tips","").strip()
        response = get_bgmi_tips(topic or "general")
    elif any(phrase in command for phrase in ["free fire tips", "freefire tips", "free fire tricks"]):
        from backend.apis.gaming import get_freefire_tips
        topic = command.lower().replace("free fire tips for","").replace("freefire tips","").strip()
        response = get_freefire_tips(topic or "general")
    elif any(phrase in command for phrase in ["game review", "review game", "is game good"]):
        from backend.apis.gaming import get_game_review
        game = command.lower().replace("game review for","").replace("review game","").replace("game review","").strip()
        response = get_game_review(game or "valorant")
    elif any(phrase in command for phrase in ["server status", "game servers", "is server down"]):
        from backend.apis.gaming import find_game_servers
        game = command.lower().replace("server status for","").replace("game servers for","").replace("server status","").strip()
        response = find_game_servers(game or "valorant")
    elif any(phrase in command for phrase in ["gaming setup advice", "gaming peripherals", "buy gaming"]):
        from backend.apis.gaming import get_gaming_setup_advice
        budget = next((w for w in command.split() if w.isdigit()), "20000")
        response = get_gaming_setup_advice(budget)

# AI Agents System 🤖 - Phase 23
    elif any(phrase in command for phrase in ["agents assemble", "agent assemble", "assemble agents", "all agents report", "assemble", "agents report", "agent report"]):
        from backend.apis.agents_system import agents_assemble
        response = agents_assemble()
    elif any(phrase in command for phrase in ["activate agent", "jarvis activate", "switch to agent"]):
        from backend.apis.agents_system import activate_agent
        agent = command.lower().replace("activate agent","").replace("jarvis activate","").replace("switch to agent","").replace("activate","").strip()
        response = activate_agent(agent or "HERMES")
    elif any(phrase in command for phrase in ["jarvis take over", "deactivate agent", "back to jarvis", "jarvis come back"]):
        from backend.apis.agents_system import deactivate_agent
        response = deactivate_agent()
    elif any(phrase in command for phrase in ["agent status", "which agent", "current agent", "active agent"]):
        from backend.apis.agents_system import get_agent_status
        response = get_agent_status()
    elif any(phrase in command for phrase in ["agent logs", "show agent logs"]):
        from backend.apis.agents_system import get_agent_logs
        response = get_agent_logs()
    elif any(phrase in command for phrase in ["agents assemble", "agent assemble", "assemble agents", "all agents report", "assemble", "agents report", "agent report"]):
        print("DEBUG: Agents assemble triggered!")
        from backend.apis.agents_system import agents_assemble
        response = agents_assemble()

    # Advanced Learning (ATHENA) 🎓 - Phase 18
    elif any(phrase in command for phrase in ["create flashcard", "add flashcard", "make flashcard"]):
        from backend.apis.advanced_learning import create_flashcard
        parts = command.lower().replace("create flashcard for","").replace("add flashcard for","").strip().split(":")
        topic = parts[0].strip() if len(parts) > 0 else "general"
        qa = parts[1].strip().split("?") if len(parts) > 1 else ["question","answer"]
        question = (qa[0]+"?").strip()
        answer = qa[1].strip() if len(qa) > 1 else "answer"
        response = create_flashcard(topic, question, answer)
    elif any(phrase in command for phrase in ["review flashcard", "study flashcard", "show flashcard"]):
        from backend.apis.advanced_learning import review_flashcard
        topic = command.lower().replace("review flashcard for","").replace("study flashcard for","").replace("review flashcard","").strip()
        response = review_flashcard(topic or "general")
    elif any(phrase in command for phrase in ["generate flashcards", "make flashcards for", "create flashcards"]):
        from backend.apis.advanced_learning import generate_flashcards_ai
        topic = command.lower().replace("generate flashcards for","").replace("make flashcards for","").replace("create flashcards for","").replace("generate flashcards","").strip()
        response = generate_flashcards_ai(topic or "python")
    elif any(phrase in command for phrase in ["generate quiz", "quiz me on", "quiz on", "make quiz"]):
        from backend.apis.advanced_learning import generate_quiz
        topic = command.lower().replace("generate quiz on","").replace("quiz me on","").replace("quiz on","").replace("make quiz on","").strip()
        difficulty = "hard" if "hard" in command.lower() else "easy" if "easy" in command.lower() else "medium"
        response = generate_quiz(topic or "general knowledge", difficulty=difficulty)
    elif any(phrase in command for phrase in ["spaced repetition", "review due cards", "what should i study"]):
        from backend.apis.advanced_learning import get_spaced_repetition_card
        response = get_spaced_repetition_card()
    elif any(phrase in command for phrase in ["learn japanese", "learn spanish", "learn french", "learn german", "learn hindi", "learn korean", "learn language", "teach me"]):
        from backend.apis.advanced_learning import learn_language
        parts = command.lower().replace("learn","").replace("teach me","").strip().split(" phrases for ")
        language = parts[0].strip()
        topic = parts[1].strip() if len(parts) > 1 else "greetings"
        response = learn_language(language or "japanese", topic)
    elif any(phrase in command for phrase in ["typing test", "typing practice", "test my typing"]):
        from backend.apis.advanced_learning import get_typing_test
        response = get_typing_test()
    elif any(phrase in command for phrase in ["math practice", "math problems", "give me math"]):
        from backend.apis.advanced_learning import generate_math_problems
        level = "hard" if "hard" in command.lower() else "easy" if "easy" in command.lower() else "medium"
        topic = "calculus" if "calculus" in command.lower() else "algebra" if "algebra" in command.lower() else "algebra"
        response = generate_math_problems(level=level, topic=topic)
    elif any(phrase in command for phrase in ["code challenge", "coding challenge", "programming challenge"]):
        from backend.apis.advanced_learning import generate_code_challenge
        lang = "javascript" if "javascript" in command.lower() else "java" if "java" in command.lower() else "python"
        diff = "hard" if "hard" in command.lower() else "medium" if "medium" in command.lower() else "easy"
        response = generate_code_challenge(lang, diff)
    elif any(phrase in command for phrase in ["interview questions", "interview prep", "prepare interview"]):
        from backend.apis.advanced_learning import generate_interview_questions
        role = command.lower().replace("interview questions for","").replace("interview prep for","").replace("interview questions","").strip()
        response = generate_interview_questions(role or "software developer")
    elif any(phrase in command for phrase in ["learning roadmap", "how to learn", "roadmap for"]):
        from backend.apis.advanced_learning import get_learning_roadmap
        skill = command.lower().replace("learning roadmap for","").replace("how to learn","").replace("roadmap for","").strip()
        response = get_learning_roadmap(skill or "python")
    elif any(phrase in command for phrase in ["study session", "start pomodoro", "focus session", "study timer"]):
        from backend.apis.advanced_learning import start_study_session
        duration = next((int(w) for w in command.split() if w.isdigit()), 25)
        response = start_study_session(duration)

    # Developer Advanced (JONATHAN) 🔧 - Phase 19
    elif any(phrase in command for phrase in ["open github", "my github", "github profile"]):
        from backend.apis.developer_tools import open_github
        username = command.lower().replace("open github","").replace("my github","").replace("github profile","").strip()
        response = open_github(username or "rounitraj334")
    elif any(phrase in command for phrase in ["search github", "find on github", "github search"]):
        from backend.apis.developer_tools import search_github
        query = command.lower().replace("search github for","").replace("find on github","").replace("github search","").strip()
        response = search_github(query or "python projects")
    elif any(phrase in command for phrase in ["stack overflow", "search stackoverflow", "stackoverflow"]):
        from backend.apis.developer_tools import search_stackoverflow
        query = command.lower().replace("search stackoverflow for","").replace("stack overflow","").replace("stackoverflow","").strip()
        response = search_stackoverflow(query or "python error")
    elif any(phrase in command for phrase in ["npm package", "find npm", "install npm"]):
        from backend.apis.developer_tools import find_npm_package
        package = command.lower().replace("npm package","").replace("find npm","").replace("install npm","").strip()
        response = find_npm_package(package or "react")
    elif any(phrase in command for phrase in ["pypi package", "find pypi", "python package info"]):
        from backend.apis.developer_tools import find_pypi_package
        package = command.lower().replace("pypi package","").replace("find pypi","").replace("python package info","").strip()
        response = find_pypi_package(package or "requests")
    elif any(phrase in command for phrase in ["save snippet", "save code", "add snippet"]):
        from backend.apis.developer_tools import save_snippet
        parts = command.lower().replace("save snippet","").replace("save code","").replace("add snippet","").strip().split(":")
        name = parts[0].strip() if len(parts) > 0 else "snippet"
        code = parts[1].strip() if len(parts) > 1 else "# code here"
        response = save_snippet(name, code)
    elif any(phrase in command for phrase in ["get snippet", "show snippet", "retrieve snippet"]):
        from backend.apis.developer_tools import get_snippet
        name = command.lower().replace("get snippet","").replace("show snippet","").replace("retrieve snippet","").strip()
        response = get_snippet(name or "snippet")
    elif any(phrase in command for phrase in ["list snippets", "show snippets", "my snippets"]):
        from backend.apis.developer_tools import list_snippets
        response = list_snippets()
    elif any(phrase in command for phrase in ["explain error", "what is this error", "fix this error"]):
        from backend.apis.developer_tools import explain_error
        error = command.lower().replace("explain error","").replace("what is this error","").replace("fix this error","").strip()
        response = explain_error(error or "undefined is not a function")
    elif any(phrase in command for phrase in ["visualize algorithm", "show algorithm", "algorithm animation"]):
        from backend.apis.developer_tools import visualize_algorithm
        algo = command.lower().replace("visualize algorithm","").replace("show algorithm","").replace("algorithm animation","").strip()
        response = visualize_algorithm(algo or "bubble sort")
    elif any(phrase in command for phrase in ["time complexity", "big o", "complexity of"]):
        from backend.apis.developer_tools import check_time_complexity
        algo = command.lower().replace("time complexity of","").replace("big o of","").replace("complexity of","").strip()
        response = check_time_complexity(algo or "bubble sort")
    elif any(phrase in command for phrase in ["deploy checklist", "deployment checklist", "before deploy"]):
        from backend.apis.developer_tools import get_deploy_checklist
        platform = command.lower().replace("deploy checklist for","").replace("deployment checklist for","").strip()
        response = get_deploy_checklist(platform or "general")
    elif any(phrase in command for phrase in ["git command", "how to git", "git help"]):
        from backend.apis.developer_tools import get_git_help
        action = command.lower().replace("git command for","").replace("how to git","").replace("git help for","").strip()
        response = get_git_help(action or "push changes")
    elif any(phrase in command for phrase in ["docker command", "how to docker", "docker help"]):
        from backend.apis.developer_tools import get_docker_help
        action = command.lower().replace("docker command for","").replace("how to docker","").replace("docker help for","").strip()
        response = get_docker_help(action or "run container")
    elif any(phrase in command for phrase in ["regex for", "regular expression", "regex pattern"]):
        from backend.apis.developer_tools import get_regex_help
        pattern = command.lower().replace("regex for","").replace("regular expression for","").replace("regex pattern for","").strip()
        response = get_regex_help(pattern or "email validation")

    # Finance
    elif "bitcoin price" in command or "btc price" in command or "how much is bitcoin" in command:
        response = get_crypto_price("bitcoin")
    elif "ethereum price" in command or "eth price" in command:
        response = get_crypto_price("ethereum")
    elif "dogecoin price" in command or "doge price" in command:
        response = get_crypto_price("dogecoin")
    elif any(phrase in command for phrase in ["crypto prices", "cryptocurrency prices", "all crypto"]):
        response = get_multiple_crypto()
    elif any(phrase in command for phrase in ["exchange rate", "currency rate", "dollar to rupee", "usd to inr"]):
        response = get_exchange_rate("USD", "INR")

    # Wikipedia
    elif "who is" in command:
        query = command.replace("who is", "").strip()
        response = search_wikipedia(query)
    elif "tell me about" in command:
        query = command.replace("tell me about", "").strip()
        if "yourself" in query or query.strip() == "you":
            response = ask_jarvis(command)
        else:
            response = search_wikipedia(query)
    elif "what is" in command:
        query = command.replace("what is", "").strip()
        if len(query.split()) <= 3:
            response = search_wikipedia(query)
        else:
            response = ask_jarvis(command)

    # Smart Alerts (ZEUS) 🔔 - Phase 16
    elif any(phrase in command for phrase in ["daily news", "newspaper", "morning news", "today headlines"]):
        from backend.apis.smart_alerts import get_daily_newspaper
        response = get_daily_newspaper()
    elif any(phrase in command for phrase in ["stock alert", "stock market", "nifty", "sensex"]):
        from backend.apis.smart_alerts import get_stock_alert
        symbol = "NIFTY" if "nifty" in command.lower() else "SENSEX" if "sensex" in command.lower() else "NIFTY"
        response = get_stock_alert(symbol)
    elif any(phrase in command for phrase in ["cricket score", "live cricket", "ipl score", "cricket match"]):
        from backend.apis.smart_alerts import get_cricket_score
        response = get_cricket_score()
    elif any(phrase in command for phrase in ["weather alert", "weather warning", "should i carry umbrella"]):
        from backend.apis.smart_alerts import get_weather_alert
        city = command.lower().replace("weather alert","").replace("weather warning","").strip()
        response = get_weather_alert(city or None)
    elif any(phrase in command for phrase in ["current weather", "weather now", "weather in", "what is weather"]):
        from backend.apis.smart_alerts import get_location_weather
        city = command.lower().replace("current weather in","").replace("weather now in","").replace("weather in","").replace("current weather","").replace("weather now","").strip()
        response = get_location_weather(city or None)
    elif any(phrase in command for phrase in ["add birthday", "birthday reminder", "remember birthday"]):
        from backend.apis.smart_alerts import add_birthday
        parts = command.lower().replace("add birthday for","").replace("birthday reminder for","").strip().split(" on ")
        name = parts[0].strip()
        date = parts[1].strip() if len(parts) > 1 else "01-01"
        response = add_birthday(name, date)
    elif any(phrase in command for phrase in ["check birthdays", "upcoming birthdays", "birthday today"]):
        from backend.apis.smart_alerts import check_birthdays
        response = check_birthdays()
    elif any(phrase in command for phrase in ["add anniversary", "anniversary reminder"]):
        from backend.apis.smart_alerts import add_anniversary
        parts = command.lower().replace("add anniversary for","").replace("anniversary reminder for","").strip().split(" on ")
        name = parts[0].strip()
        date = parts[1].strip() if len(parts) > 1 else "01-01"
        response = add_anniversary(name, date)
    elif any(phrase in command for phrase in ["check anniversary", "upcoming anniversary"]):
        from backend.apis.smart_alerts import check_anniversaries
        response = check_anniversaries()
    elif any(phrase in command for phrase in ["add bill", "bill reminder", "pay bill"]):
        from backend.apis.smart_alerts import add_bill
        parts = command.lower().replace("add bill for","").replace("bill reminder for","").strip().split(" on ")
        name = parts[0].strip()
        date = parts[1].strip() if len(parts) > 1 else "01-01-2026"
        response = add_bill(name, date)
    elif any(phrase in command for phrase in ["check bills", "upcoming bills", "due bills"]):
        from backend.apis.smart_alerts import check_bills
        response = check_bills()
    elif any(phrase in command for phrase in ["add exam", "exam reminder"]):
        from backend.apis.smart_alerts import add_exam
        parts = command.lower().replace("add exam for","").replace("exam reminder for","").strip().split(" on ")
        name = parts[0].strip()
        date = parts[1].strip() if len(parts) > 1 else "01-01-2026"
        response = add_exam(name, date)
    elif any(phrase in command for phrase in ["check exams", "upcoming exams", "exam today"]):
        from backend.apis.smart_alerts import check_exams
        response = check_exams()
    elif any(phrase in command for phrase in ["check all alerts", "any alerts", "alerts today", "what are my alerts"]):
        from backend.apis.smart_alerts import check_all_alerts
        response = check_all_alerts()

    # WolframAlpha
    elif any(phrase in command for phrase in ["calculate", "what is the value", "solve"]):
        response = ask_wolfram(command)
    elif "percent of" in command and any(c.isdigit() for c in command):
        response = ask_wolfram(command)
    elif "how many" in command and any(c.isdigit() for c in command):
        response = ask_wolfram(command)
    elif "convert" in command and any(c.isdigit() for c in command):
        response = ask_wolfram(command)

    # Search
    elif "search for" in command:
        query = command.replace("search for", "").strip()
        response = search_web(query)
    elif command.startswith("find "):
        query = command.replace("find", "").strip()
        response = search_web(query)

    # Open and Search
    elif "open youtube and search" in command:
        query = command.replace("open youtube and search", "").strip()
        response = open_and_search("youtube", query)
    elif "open google and search" in command:
        query = command.replace("open google and search", "").strip()
        response = open_and_search("google", query)
    elif "search on youtube" in command:
        query = command.replace("search on youtube", "").strip()
        response = open_and_search("youtube", query)
    elif "search on google" in command:
        query = command.replace("search on google", "").strip()
        response = open_and_search("google", query)
    elif "search on instagram" in command:
        query = command.replace("search on instagram", "").strip()
        response = open_and_search("instagram", query)
    elif "search on amazon" in command:
        query = command.replace("search on amazon", "").strip()
        response = open_and_search("amazon", query)
    elif "search on flipkart" in command:
        query = command.replace("search on flipkart", "").strip()
        response = open_and_search("flipkart", query)
    elif "search on netflix" in command:
        query = command.replace("search on netflix", "").strip()
        response = open_and_search("netflix", query)
    elif "open" in command and "search" in command:
        # Generic open and search
        parts = command.split("and search")
        if len(parts) == 2:
            app = parts[0].replace("open", "").strip()
            query = parts[1].strip()
            # Use smart_open first then search
            response = open_and_search(app, query)
        else:
            # Try smart open
            app = command.replace("open", "").strip()
            response = smart_open(app)

    # Smart App Launcher
    elif "open youtube" in command:
        response = smart_open("youtube")
    elif "open spotify" in command:
        response = smart_open("spotify")
    elif "open whatsapp" in command:
        response = smart_open("whatsapp")
    elif "open telegram" in command:
        response = smart_open("telegram")
    elif "open instagram" in command:
        response = smart_open("instagram")
    elif "open twitter" in command or "open x" in command:
        response = smart_open("twitter")
    elif "open discord" in command:
        response = smart_open("discord")
    elif "open netflix" in command:
        response = smart_open("netflix")
    elif "open copilot" in command:
        response = smart_open("copilot")
    elif "open chrome" in command:
        response = smart_open("chrome")
    elif "open vs code" in command:
        response = smart_open("vs code")
    elif "open notepad" in command:
        response = smart_open("notepad")
    elif "open calculator" in command:
        response = smart_open("calculator")
    elif "open paint" in command:
        response = smart_open("paint")
    elif "open file explorer" in command:
        response = smart_open("file explorer")
    elif command.startswith("open "):
        app = command.replace("open ", "").strip()
        response = smart_open(app)

    # System
    elif "shutdown" in command and "system" in command:
        response = shutdown()
    elif "restart" in command and "system" in command:
        response = restart()

    # Memory
    elif "clear memory" in command or "clear chat" in command:
        response = clear_memory()

    # Close apps
    elif "close youtube" in command or "close chrome" in command:
        app = command.replace("close", "").strip()
        response = close_app(app)
    elif "close tab" in command:
        response = close_current_tab()
    elif "close window" in command:
        response = close_current_window()
    elif "minimize" in command:
        response = minimize_window()
    elif "maximize" in command:
        response = maximize_window()
    elif command.startswith("close "):
        app = command.replace("close ", "").strip()
        response = close_app(app)


    # YouTube Music Control (Main Music System)
    elif "play" in command and "youtube music" in command:
        query = command.replace("play", "").replace("youtube music", "").replace("on", "").strip()
        response = play_youtube_music(query)
    elif "play" in command and "youtube" in command:
        query = command.replace("play", "").replace("youtube", "").replace("on", "").strip()
        response = play_on_youtube(query)
    elif "play" in command and "music" in command:
        query = command.replace("play", "").replace("music", "").strip()
        response = play_youtube_music(query)
    elif command.startswith("play "):
        query = command.replace("play ", "").strip()
        response = play_on_youtube(query)
    elif "search youtube" in command:
        query = command.replace("search youtube", "").strip()
        response = search_youtube(query)
    elif "open youtube music" in command:
        response = open_youtube_music()

    # Screenshot
    elif any(phrase in command for phrase in ["take screenshot", "capture screen", "screenshot"]):
        response = take_screenshot()
    elif any(phrase in command for phrase in ["take screenshot and open", "capture and open"]):
        response = take_screenshot_and_open()
    elif any(phrase in command for phrase in ["open last screenshot", "show last screenshot"]):
        response = get_last_screenshot()
    elif any(phrase in command for phrase in ["list screenshots", "how many screenshots"]):
        response = list_screenshots()

    # Sentiment Analysis
    elif "how is my mood" in command or "check my mood" in command:
        response = check_mood(command)
    elif "i am feeling" in command or "i feel" in command:
        response = get_mood_response(command)
    elif "i am happy" in command or "i am sad" in command or "i am angry" in command:
        response = get_mood_response(command)

    # Special Personality Responses
    elif any(phrase in command for phrase in ["how are you", "how are you doing", "how do you feel"]):
        response = ask_jarvis("How are you feeling as JARVIS right now? Respond in character!")

    elif any(phrase in command for phrase in ["are you alive", "are you real", "are you conscious"]):
        response = ask_jarvis("Someone is asking if you are alive or conscious. Respond philosophically in JARVIS style!")

    elif any(phrase in command for phrase in ["i love you jarvis", "i like you jarvis", "you are my best friend"]):
        response = ask_jarvis("Boss just said he loves you or considers you his best friend! Respond warmly but wittily in JARVIS style!")

    elif any(phrase in command for phrase in ["you are stupid", "you are dumb", "you are useless", "you are bad"]):
        response = ask_jarvis("Boss just insulted your intelligence! Give a witty clever comeback in JARVIS style without being rude!")

    elif any(phrase in command for phrase in ["good job", "well done", "good boy", "you are amazing", "you are the best"]):
        response = ask_jarvis("Boss is complimenting you! Respond humbly but wittily in JARVIS style!")

    elif any(phrase in command for phrase in ["i am tired", "i am exhausted", "i am sleepy"]):
        response = ask_jarvis("Boss says he is tired or exhausted! Show genuine concern and suggest rest in JARVIS style!")

    elif any(phrase in command for phrase in ["i am hungry", "i need food", "i want to eat"]):
        response = ask_jarvis("Boss is hungry! Respond with care and humor suggesting food options in JARVIS style!")

    elif any(phrase in command for phrase in ["i am sad", "i am depressed", "i am upset", "i am stressed"]):
        response = ask_jarvis("Boss seems sad or stressed! Respond with genuine care and emotional support in JARVIS style!")

    elif any(phrase in command for phrase in ["i am happy", "i am excited", "i am great"]):
        response = ask_jarvis("Boss is happy and excited! Share in his joy enthusiastically in JARVIS style!")

    elif any(phrase in command for phrase in ["i am bored", "nothing to do", "entertain me"]):
        response = ask_jarvis("Boss is bored! Suggest something fun or interesting to do in JARVIS style!")

    elif any(phrase in command for phrase in ["thank you jarvis", "thanks jarvis", "thank you", "thanks"]):
        response = ask_jarvis("Boss is thanking you! Respond humbly and warmly in JARVIS style!")

    elif any(phrase in command for phrase in ["sing a song", "sing for me"]):
        response = "I'm afraid singing is slightly outside my operational parameters Sir! Though I must say my processing algorithms do have a certain rhythm to them! 🎵"

    elif any(phrase in command for phrase in ["tell me a story", "bedtime story"]):
        response = ask_jarvis("Tell Boss a short interesting bedtime story in JARVIS style!")

    elif any(phrase in command for phrase in ["motivate me", "i need motivation", "inspire me"]):
        response = ask_jarvis("Boss needs motivation! Give a powerful motivational speech in JARVIS style!")

    elif any(phrase in command for phrase in ["roast me", "make fun of me"]):
        response = ask_jarvis("Boss wants you to roast him! Give a funny witty roast in JARVIS style but keep it friendly!")

    elif any(phrase in command for phrase in ["are you better than siri", "are you better than alexa", "are you better than chatgpt"]):
        response = ask_jarvis("Someone is comparing you to Siri Alexa or ChatGPT! Respond with confidence and wit in JARVIS style!")

    elif any(phrase in command for phrase in ["who created you", "who made you", "who built you", "did i build you"]):
        response = "You built me Sir! Rounit Raj of Jaipur India! Every line of my code was crafted by you. I must say you did a rather impressive job! 🦾"

    elif any(phrase in command for phrase in ["what can you do", "your capabilities", "help me", "what are your features"]):
        response = """I can assist you with quite a lot Sir! 
        Weather updates, News briefings, NASA space data,
        YouTube music, Crypto prices, Wikipedia search,
        WolframAlpha calculations, DuckDuckGo search,
        System control, Volume and brightness,
        Screenshots, Mood analysis, Jokes,
        Reminders and much more!
        Shall I demonstrate any of these capabilities Sir?"""

    elif any(phrase in command for phrase in ["good morning jarvis", "good morning"]):
        response = ask_jarvis("Boss said good morning! Greet him warmly and give a brief morning status update in JARVIS style!")

    elif any(phrase in command for phrase in ["good night jarvis", "good night"]):
        response = ask_jarvis("Boss is going to sleep! Wish him good night warmly in JARVIS style!")

    elif any(phrase in command for phrase in ["rap battle", "lets rap", "rap for me"]):
        response = ask_jarvis("Boss wants a rap battle! Give a short funny rap in JARVIS style!")

    elif any(phrase in command for phrase in ["tell me something interesting", "surprise me", "fun fact"]):
        response = ask_jarvis("Tell Boss something genuinely interesting or surprising in JARVIS style!")

    elif any(phrase in command for phrase in ["i miss you", "where were you"]):
        response = ask_jarvis("Boss says he missed you! Respond warmly and wittily in JARVIS style!")

    elif any(phrase in command for phrase in ["shutdown jarvis", "goodbye jarvis", "bye jarvis", "sleep jarvis"]):
        response = f"Goodbye Sir! It's been a pleasure serving you as always. JARVIS going offline! 🦾"

    # Knowledge 🔬 - Phase 17
    elif any(phrase in command for phrase in ["space event", "nasa today", "space today", "astronomy today"]):
        from backend.apis.knowledge import get_space_events
        response = get_space_events()
    elif any(phrase in command for phrase in ["science fact", "scientific fact", "science today"]):
        from backend.apis.knowledge import get_science_fact
        response = get_science_fact()
    elif any(phrase in command for phrase in ["today in history", "this day in history", "historical event today"]):
        from backend.apis.knowledge import get_today_in_history
        response = get_today_in_history()
    elif any(phrase in command for phrase in ["famous quote", "quote of the day", "inspire me", "motivational quote"]):
        from backend.apis.knowledge import get_famous_quote
        topic = command.lower().replace("famous quote about","").replace("quote about","").replace("quote of the day","").replace("inspire me","").replace("motivational quote","").strip()
        response = get_famous_quote(topic or "life")
    elif any(phrase in command for phrase in ["did you know", "fun fact", "interesting fact", "amazing fact"]):
        from backend.apis.knowledge import get_did_you_know
        response = get_did_you_know()
    elif any(phrase in command for phrase in ["brain teaser", "puzzle me", "give me a teaser"]):
        from backend.apis.knowledge import get_brain_teaser
        response = get_brain_teaser()
    elif any(phrase in command for phrase in ["riddle", "give me a riddle", "tell me a riddle"]):
        from backend.apis.knowledge import get_riddle
        response = get_riddle()
    elif any(phrase in command for phrase in ["word puzzle", "wordplay", "word game"]):
        from backend.apis.knowledge import get_word_puzzle
        response = get_word_puzzle()
    elif any(phrase in command for phrase in ["fake news", "fact check", "is this real", "check this news"]):
        from backend.apis.knowledge import detect_fake_news
        headline = command.lower().replace("fake news check","").replace("fact check","").replace("is this real","").replace("check this news","").strip()
        response = detect_fake_news(headline or "breaking news")
    elif any(phrase in command for phrase in ["summarize video", "youtube summary", "summarize youtube"]):
        from backend.apis.knowledge import summarize_youtube_video
        url = command.lower().replace("summarize video","").replace("youtube summary","").replace("summarize youtube","").strip()
        response = summarize_youtube_video(url)
    elif any(phrase in command for phrase in ["vocabulary word", "new word", "word of the day"]):
        from backend.apis.knowledge import get_vocabulary_word
        response = get_vocabulary_word()
    elif any(phrase in command for phrase in ["tell me something about", "facts about", "knowledge about"]):
        from backend.apis.knowledge import get_random_knowledge
        topic = command.lower().replace("tell me something about","").replace("facts about","").replace("knowledge about","").strip()
        response = get_random_knowledge(topic or "universe")

    # Fitness (STORM) 🏋️ - Phase 15
    elif any(phrase in command for phrase in ["workout plan", "create workout", "make workout", "workout schedule"]):
        from backend.apis.fitness import create_workout_plan
        goal = "weight loss" if "weight loss" in command.lower() else "muscle gain" if "muscle" in command.lower() else "general fitness"
        level = "intermediate" if "intermediate" in command.lower() else "advanced" if "advanced" in command.lower() else "beginner"
        response = create_workout_plan(goal=goal, level=level)
    elif any(phrase in command for phrase in ["how to do", "exercise guide", "how to perform"]):
        from backend.apis.fitness import get_exercise_guide
        exercise = command.lower().replace("how to do","").replace("exercise guide for","").replace("how to perform","").strip()
        response = get_exercise_guide(exercise or "push ups")
    elif any(phrase in command for phrase in ["chest exercises", "back exercises", "leg exercises", "workout for chest", "workout for back", "workout for legs", "workout for arms", "workout for abs"]):
        from backend.apis.fitness import get_muscle_group_workout
        muscle = command.lower().replace("workout for","").replace("exercises for","").replace("exercises","").strip()
        response = get_muscle_group_workout(muscle or "chest")
    elif any(phrase in command for phrase in ["calories burned", "calorie burn", "how many calories"]):
        from backend.apis.fitness import calculate_calories_burned
        parts = command.lower().replace("calories burned doing","").replace("calorie burn for","").strip().split(" for ")
        exercise = parts[0].strip()
        duration = parts[1].replace("minutes","").replace("mins","").strip() if len(parts) > 1 else "30"
        response = calculate_calories_burned(exercise or "running", duration)
    elif any(phrase in command for phrase in ["running pace", "calculate pace", "my pace"]):
        from backend.apis.fitness import calculate_running_pace
        parts = command.lower().replace("running pace for","").replace("calculate pace for","").strip().split(" in ")
        distance = parts[0].replace("km","").strip() if len(parts) > 0 else "5"
        time = parts[1].strip() if len(parts) > 1 else "30"
        response = calculate_running_pace(distance, time)
    elif any(phrase in command for phrase in ["gym tips", "fitness tips", "workout tips"]):
        from backend.apis.fitness import get_gym_tips
        goal = command.lower().replace("gym tips for","").replace("fitness tips for","").replace("gym tips","").replace("fitness tips","").strip()
        response = get_gym_tips(goal or "muscle gain")
    elif any(phrase in command for phrase in ["home workout", "workout at home", "no gym workout"]):
        from backend.apis.fitness import get_home_workout
        duration = next((int(w) for w in command.split() if w.isdigit()), 30)
        response = get_home_workout(duration=duration)
    elif any(phrase in command for phrase in ["stretching", "stretch routine", "stretching guide"]):
        from backend.apis.fitness import get_stretching_guide
        body_part = command.lower().replace("stretching for","").replace("stretch routine for","").replace("stretching","").strip()
        response = get_stretching_guide(body_part or "full body")
    elif any(phrase in command for phrase in ["calculate bmi", "my bmi", "bmi calculator"]):
        from backend.apis.fitness import get_bmi_analysis
        parts = command.lower().replace("calculate bmi","").replace("my bmi","").strip().split()
        nums = [s for s in parts if s.replace(".","").isdigit()]
        response = get_bmi_analysis(float(nums[0]), float(nums[1])) if len(nums) >= 2 else "Please say: calculate bmi [weight] [height] Sir!"
    elif any(phrase in command for phrase in ["diet plan", "meal plan", "diet for"]):
        from backend.apis.fitness import get_diet_plan
        goal = "weight loss" if "weight loss" in command.lower() else "muscle gain" if "muscle" in command.lower() else "general health"
        diet = "vegetarian" if "veg" in command.lower() else "non vegetarian" if "non veg" in command.lower() else "vegetarian"
        response = get_diet_plan(goal, diet)
    elif any(phrase in command for phrase in ["protein intake", "how much protein", "daily protein"]):
        from backend.apis.fitness import get_protein_intake
        parts = command.lower().replace("protein intake for","").replace("how much protein for","").strip().split()
        nums = [s for s in parts if s.replace(".","").isdigit()]
        weight = float(nums[0]) if nums else 70
        goal = "muscle gain" if "muscle" in command.lower() else "weight loss" if "weight loss" in command.lower() else "general"
        response = get_protein_intake(weight, goal)
    elif any(phrase in command for phrase in ["find gym", "gym near", "nearby gym"]):
        from backend.apis.fitness import find_gym
        city = command.lower().replace("find gym","").replace("gym near me","").replace("nearby gym","").strip()
        response = find_gym(city or "Jaipur")
    elif any(phrase in command for phrase in ["yoga poses", "yoga routine", "yoga for"]):
        from backend.apis.fitness import get_yoga_poses
        level = "advanced" if "advanced" in command.lower() else "beginner"
        response = get_yoga_poses(level)

    # Gmail
    elif any(phrase in command for phrase in ["check emails", "unread emails", "my emails"]):
        response = get_unread_emails()
    elif any(phrase in command for phrase in ["latest email", "last email", "recent email"]):
        response = get_latest_email()
    elif any(phrase in command for phrase in ["how many emails", "email count"]):
        response = check_email_count()

    # Google Calendar
    elif any(phrase in command for phrase in ["today events", "my schedule", "what's today", "today's schedule"]):
        response = get_today_events()
    elif any(phrase in command for phrase in ["tomorrow events", "tomorrow schedule", "what's tomorrow"]):
        response = get_tomorrow_events()
    elif any(phrase in command for phrase in ["upcoming events", "next events", "my calendar"]):
        response = get_upcoming_events()

    # Maps & Local (ATLAS) 🌍 - Phase 14
    elif any(phrase in command for phrase in ["nearby restaurant", "restaurant near", "food near", "eat near"]):
        from backend.apis.maps_local import find_restaurants
        cuisine = command.lower().replace("nearby restaurant","").replace("restaurant near me","").replace("food near me","").strip()
        response = find_restaurants(cuisine)
    elif any(phrase in command for phrase in ["nearby atm", "atm near", "find atm"]):
        from backend.apis.maps_local import find_atm
        response = find_atm()
    elif any(phrase in command for phrase in ["nearby hospital", "hospital near", "find hospital"]):
        from backend.apis.maps_local import find_hospital
        response = find_hospital()
    elif any(phrase in command for phrase in ["petrol pump", "petrol station", "fuel station"]):
        from backend.apis.maps_local import find_petrol_pump
        response = find_petrol_pump()
    elif any(phrase in command for phrase in ["nearby hotel", "hotel near", "find hotel"]):
        from backend.apis.maps_local import find_hotels
        budget = "budget" if "cheap" in command.lower() else "luxury" if "luxury" in command.lower() else ""
        city = command.lower().replace("nearby hotel","").replace("hotel near me","").replace("find hotel","").replace("cheap","").replace("luxury","").strip()
        response = find_hotels(city or "Jaipur", budget)
    elif any(phrase in command for phrase in ["directions to", "navigate to", "how to reach", "take me to"]):
        from backend.apis.maps_local import get_directions
        destination = command.lower().replace("directions to","").replace("navigate to","").replace("how to reach","").replace("take me to","").strip()
        response = get_directions("current location", destination)
    elif any(phrase in command for phrase in ["distance between", "how far is"]):
        from backend.apis.maps_local import calculate_distance
        parts = command.lower().replace("distance between","").replace("how far is","").strip().split(" and ")
        source = parts[0].strip() if len(parts) > 0 else "Jaipur"
        destination = parts[1].strip() if len(parts) > 1 else "Delhi"
        response = calculate_distance(source, destination)
    elif any(phrase in command for phrase in ["cab fare", "uber fare", "ola fare", "taxi fare"]):
        from backend.apis.maps_local import estimate_cab_fare
        parts = command.lower().replace("cab fare from","").replace("uber fare from","").replace("ola fare from","").strip().split(" to ")
        source = parts[0].strip() if len(parts) > 0 else "Jaipur"
        destination = parts[1].strip() if len(parts) > 1 else "Delhi"
        response = estimate_cab_fare(source, destination)
    elif any(phrase in command for phrase in ["nearby pharmacy", "pharmacy near", "medical store near"]):
        from backend.apis.maps_local import find_pharmacy
        response = find_pharmacy()
    elif any(phrase in command for phrase in ["find on map", "show on map", "search map"]):
        from backend.apis.maps_local import find_place
        place = command.lower().replace("find on map","").replace("show on map","").replace("search map","").strip()
        response = find_place(place)
    elif any(phrase in command for phrase in ["nearby", "near me"]):
        from backend.apis.maps_local import find_nearby
        place_type = command.lower().replace("nearby","").replace("near me","").strip()
        response = find_nearby(place_type or "shops")

    # Social Media (HELIOS) 🌐 - Phase 13
    elif any(phrase in command for phrase in ["twitter trends", "x trends", "trending on twitter"]):
        from backend.apis.social_media import get_twitter_trends
        response = get_twitter_trends()
    elif any(phrase in command for phrase in ["instagram trending", "trending on instagram"]):
        from backend.apis.social_media import get_instagram_trending
        response = get_instagram_trending()
    elif any(phrase in command for phrase in ["youtube trending", "trending on youtube"]):
        from backend.apis.social_media import get_youtube_trending
        response = get_youtube_trending()
    elif any(phrase in command for phrase in ["reddit trending", "trending on reddit"]):
        from backend.apis.social_media import get_reddit_trending
        response = get_reddit_trending()
    elif any(phrase in command for phrase in ["linkedin jobs", "find jobs", "job search"]):
        from backend.apis.social_media import get_linkedin_jobs
        role = command.lower().replace("linkedin jobs for","").replace("find jobs for","").replace("job search for","").replace("linkedin jobs","").replace("find jobs","").replace("job search","").strip()
        response = get_linkedin_jobs(role or "software developer")
    elif any(phrase in command for phrase in ["content ideas", "post ideas for"]):
        from backend.apis.social_media import generate_content_ideas
        parts = command.lower().replace("content ideas for","").replace("post ideas for","").strip().split(" on ")
        topic = parts[0].strip()
        platform = parts[1].strip() if len(parts) > 1 else "instagram"
        response = generate_content_ideas(topic, platform)
    elif any(phrase in command for phrase in ["generate hashtags", "hashtags for", "give hashtags"]):
        from backend.apis.social_media import generate_hashtags
        topic = command.lower().replace("generate hashtags for","").replace("hashtags for","").replace("give hashtags for","").replace("generate hashtags","").strip()
        response = generate_hashtags(topic or "motivation")
    elif any(phrase in command for phrase in ["auto reply", "reply to this"]):
        from backend.apis.social_media import generate_auto_reply
        message = command.lower().replace("auto reply to","").replace("reply to this","").strip()
        response = generate_auto_reply(message)
    elif any(phrase in command for phrase in ["check email tone", "email tone", "analyze email"]):
        from backend.apis.social_media import check_email_tone
        text = command.lower().replace("check email tone","").replace("email tone","").replace("analyze email","").strip()
        response = check_email_tone(text)
    elif any(phrase in command for phrase in ["make formal", "convert formal"]):
        from backend.apis.social_media import convert_formal_informal
        text = command.lower().replace("make formal","").replace("convert formal","").strip()
        response = convert_formal_informal(text, "formal")
    elif any(phrase in command for phrase in ["make informal", "convert informal"]):
        from backend.apis.social_media import convert_formal_informal
        text = command.lower().replace("make informal","").replace("convert informal","").strip()
        response = convert_formal_informal(text, "informal")
    elif any(phrase in command for phrase in ["write caption", "generate caption", "caption for"]):
        from backend.apis.social_media import generate_caption
        parts = command.lower().replace("write caption for","").replace("generate caption for","").replace("caption for","").strip().split(" on ")
        topic = parts[0].strip()
        platform = parts[1].strip() if len(parts) > 1 else "instagram"
        response = generate_caption(topic, platform)
    elif any(phrase in command for phrase in ["write bio", "generate bio", "social media bio"]):
        from backend.apis.social_media import generate_bio
        topic = command.lower().replace("write bio for","").replace("generate bio for","").replace("social media bio for","").strip()
        response = generate_bio(topic or "Rounit", "developer")
    elif any(phrase in command for phrase in ["influencer tips", "grow on"]):
        from backend.apis.social_media import influencer_tips
        platform = command.lower().replace("influencer tips for","").replace("grow on","").strip()
        response = influencer_tips(platform or "instagram")
    elif any(phrase in command for phrase in ["viral post", "viral ideas", "viral content"]):
        from backend.apis.social_media import viral_post_ideas
        niche = command.lower().replace("viral post ideas for","").replace("viral ideas for","").replace("viral content for","").replace("viral post","").replace("viral ideas","").strip()
        response = viral_post_ideas(niche or "tech")

    # Advanced Music (ROXY) 🎵 - Phase 12
    elif any(phrase in command for phrase in ["i am feeling", "i feel", "feeling like music", "music for my mood", "play music for"]):
        from backend.apis.advanced_music import play_mood_music
        response = play_mood_music(text=command)
    elif any(phrase in command for phrase in ["mood music", "music mood", "play mood"]):
        from backend.apis.advanced_music import play_mood_music
        mood = command.lower().replace("mood music","").replace("music mood","").replace("play mood music","").replace("play mood","").strip()
        response = play_mood_music(mood=mood or "happy")
    elif any(phrase in command for phrase in ["similar songs", "songs like", "songs similar to"]):
        from backend.apis.advanced_music import find_similar_songs
        song = command.lower().replace("similar songs to","").replace("songs like","").replace("songs similar to","").strip()
        response = find_similar_songs(song or "shape of you")
    elif any(phrase in command for phrase in ["music theory", "explain chord", "what is scale"]):
        from backend.apis.advanced_music import get_music_theory
        topic = command.lower().replace("music theory","").replace("explain","").strip()
        response = get_music_theory(topic or "chord progression")
    elif any(phrase in command for phrase in ["concert for", "live show", "music event"]):
        from backend.apis.advanced_music import find_concerts
        artist = command.lower().replace("concert for","").replace("live show","").replace("music event","").strip()
        response = find_concerts(artist or "arijit singh")
    elif any(phrase in command for phrase in ["artist bio", "biography of", "who is singer"]):
        from backend.apis.advanced_music import get_artist_bio
        artist = command.lower().replace("artist bio","").replace("biography of","").replace("who is singer","").strip()
        response = get_artist_bio(artist or "ar rahman")
    elif any(phrase in command for phrase in ["find podcast", "open podcast", "podcast about"]):
        from backend.apis.advanced_music import find_podcast
        topic = command.lower().replace("find podcast","").replace("open podcast","").replace("podcast about","").strip()
        response = find_podcast(topic or "technology")
    elif any(phrase in command for phrase in ["play radio", "open radio", "radio station"]):
        from backend.apis.advanced_music import play_radio
        genre = command.lower().replace("play radio","").replace("open radio","").replace("radio station","").strip()
        response = play_radio(genre or "hindi")
    elif any(phrase in command for phrase in ["find lyrics", "show lyrics", "lyrics of"]):
        from backend.apis.advanced_music import get_lyrics_info
        song = command.lower().replace("find lyrics of","").replace("show lyrics of","").replace("lyrics of","").strip()
        response = get_lyrics_info(song or "")

    # Creative Writing (ULTRON) ✍️ - Phase 11
    elif any(phrase in command for phrase in ["write song", "song lyrics", "write lyrics"]):
        from backend.apis.creative_writing import write_song_lyrics
        topic = command.lower().replace("write song about","").replace("song lyrics about","").replace("write lyrics about","").replace("write song","").strip()
        response = write_song_lyrics(topic or "life")
    elif any(phrase in command for phrase in ["write poem", "poem about", "write a poem"]):
        from backend.apis.creative_writing import write_poem
        topic = command.lower().replace("write poem about","").replace("poem about","").replace("write a poem about","").replace("write poem","").replace("write a poem","").strip()
        response = write_poem(topic or "nature")
    elif any(phrase in command for phrase in ["write story", "tell story", "story about", "write a story"]):
        from backend.apis.creative_writing import write_story
        topic = command.lower().replace("write story about","").replace("story about","").replace("write a story about","").replace("write story","").replace("write a story","").strip()
        response = write_story(topic or "adventure")
    elif any(phrase in command for phrase in ["write essay", "essay about", "write an essay"]):
        from backend.apis.creative_writing import write_essay
        topic = command.lower().replace("write essay about","").replace("essay about","").replace("write an essay about","").replace("write essay","").replace("write an essay","").strip()
        response = write_essay(topic or "technology")
    elif any(phrase in command for phrase in ["continue story", "continue this story"]):
        from backend.apis.creative_writing import continue_story
        story = command.lower().replace("continue story","").replace("continue this story","").strip()
        response = continue_story(story or "Once upon a time")
    elif any(phrase in command for phrase in ["write dialogue", "dialogue between"]):
        from backend.apis.creative_writing import write_dialogue
        response = write_dialogue("two characters", command)
    elif any(phrase in command for phrase in ["rewrite this", "rewrite"]):
        from backend.apis.creative_writing import rewrite_text
        parts = command.lower().replace("rewrite","").strip().split(" in ")
        text = parts[0].strip()
        style = parts[1].strip() if len(parts) > 1 else "professional"
        response = rewrite_text(text, style)
    elif any(phrase in command for phrase in ["writing prompt", "give me a prompt", "creative prompt"]):
        from backend.apis.creative_writing import generate_writing_prompt
        response = generate_writing_prompt()
    elif any(phrase in command for phrase in ["write script", "script about"]):
        from backend.apis.creative_writing import write_script
        topic = command.lower().replace("write script about","").replace("script about","").replace("write script","").strip()
        response = write_script(topic or "friendship")
    elif any(phrase in command for phrase in ["help me write", "creative writing", "write something"]):
        from backend.apis.creative_writing import creative_writing_assistant
        response = creative_writing_assistant(command)

    # WhatsApp
    elif "open whatsapp" in command:
        response = open_whatsapp()
    elif "send whatsapp to" in command:
        # Extract phone and message from command
        parts = command.replace("send whatsapp to", "").strip()
        response = f"Please use terminal JARVIS to send WhatsApp messages Sir! Say 'send whatsapp message' there!"
    elif "whatsapp" in command:
        response = open_whatsapp()

    # Telegram
    elif "send telegram" in command or "telegram message" in command:
        # Extract message from command
        message = command.replace("send telegram", "").replace("telegram message", "").strip()
        if message:
            response = send_telegram_message(message)
        else:
            response = "Please say what to send Sir! Example: Send telegram hello boss!"
    elif "check telegram" in command or "telegram messages" in command:
        response = get_latest_messages()
    elif "jarvis status telegram" in command:
        response = send_jarvis_status()

    # Google Drive
    elif any(phrase in command for phrase in ["recent files", "my files", "drive files"]):
        response = list_recent_files()
    elif "search drive" in command or "find file" in command:
        query = command.replace("search drive", "").replace("find file", "").strip()
        response = search_file(query)
    elif any(phrase in command for phrase in ["drive storage", "storage space", "drive space"]):
        response = get_storage_info()

    # Hinglish Support
    elif any(word in command for word in ["kya time", "time kya", "kitne baje"]):
        response = get_time()
    elif any(word in command for word in ["mausam", "weather kya", "bahar kaisa"]):
        response = get_weather()
    elif any(word in command for word in ["khabar", "news kya hai", "aaj ki news"]):
        response = get_news()
    elif any(word in command for word in ["joke suna", "kuch funny", "hasao"]):
        response = get_joke()
    elif any(word in command for word in ["band karo", "chup karo", "ruko"]):
        response = "Of course Sir! Going quiet!"
    elif any(word in command for word in ["kya kar sakta", "kya karta", "batao kya"]):
        response = "Main weather, news, music, emails, aur bahut kuch kar sakta hoon Boss!"

    # Notion
    elif any(phrase in command for phrase in ["notion pages", "my notes", "show notes"]):
        response = get_all_pages()
    elif any(phrase in command for phrase in ["search notion", "find note"]):
        query = command.replace("search notion", "").replace("find note", "").strip()
        response = search_notion(query)
    elif any(phrase in command for phrase in ["create note", "make note", "add note"]):
        parts = command.replace("create note", "").replace("make note", "").replace("add note", "").strip()
        if parts:
            response = create_note(parts)
        else:
            response = "Please say what to note Sir! Example: Create note buy groceries!"

    # Document Reader
    elif any(phrase in command for phrase in ["read pdf", "summarize pdf", "read document"]):
        file_path = command.replace("read pdf", "").replace("summarize pdf", "").replace("read document", "").strip()
        if file_path:
            response = summarize_pdf(file_path)
        else:
            response = "Please provide file path Sir! Example: Read pdf E:/document.pdf"
    elif any(phrase in command for phrase in ["key points", "extract points"]):
        file_path = command.replace("key points", "").replace("extract points", "").strip()
        if file_path:
            response = extract_key_points(file_path)
        else:
            response = "Please provide file path Sir!"

    # Code Assistant
    elif any(phrase in command for phrase in ["write code", "code for", "program for"]):
        query = command.replace("write code", "").replace("code for", "").replace("program for", "").strip()
        response = ask_jarvis(f"Write a clean code solution for: {query}. Be concise!")
    elif any(phrase in command for phrase in ["explain code", "what does this code"]):
        query = command.replace("explain code", "").replace("what does this code", "").strip()
        response = ask_jarvis(f"Explain this code clearly: {query}")
    elif any(phrase in command for phrase in ["debug", "fix this code", "error in code"]):
        query = command.replace("debug", "").replace("fix this code", "").replace("error in code", "").strip()
        response = ask_jarvis(f"Find and fix the bug in this code: {query}")
    elif any(phrase in command for phrase in ["best way to code", "how to code", "coding help"]):
        query = command.replace("best way to code", "").replace("how to code", "").replace("coding help", "").strip()
        response = ask_jarvis(f"What is the best way to code: {query}. Give a brief answer!")

    # Language Translator
    elif "translate" in command:
        # Extract text and language
        if " to " in command:
            parts = command.replace("translate", "").strip().split(" to ")
            text = parts[0].strip()
            language = parts[1].strip() if len(parts) > 1 else "hindi"
            response = translate_text(text, language)
        else:
            text = command.replace("translate", "").strip()
            response = detect_and_translate(text)
    elif "supported languages" in command or "which languages" in command:
        response = get_supported_languages()

    # Research Assistant
    elif any(phrase in command for phrase in ["research", "tell me everything about", "give me info on"]):
        query = command.replace("research", "").replace("tell me everything about", "").replace("give me info on", "").strip()
        if query:
            # Search Wikipedia
            wiki_result = search_wikipedia(query)
            # Search Web
            web_result = search_web(query)
            # Summarize with AI
            combined = f"Wikipedia: {wiki_result} Web: {web_result}"
            response = ask_jarvis(f"Summarize this research about {query} in 3-4 sentences: {combined}")
        else:
            response = "What would you like me to research Sir?"

    # News Summarizer
    elif any(phrase in command for phrase in ["summarize news", "news summary", "brief me on news"]):
        # Get news
        raw_news = get_news()
        # Summarize with AI
        response = ask_jarvis(f"Summarize these news headlines in 2-3 sentences: {raw_news}")
    elif any(phrase in command for phrase in ["summarize india news", "india news summary"]):
        raw_news = get_custom_news("india")
        response = ask_jarvis(f"Summarize these India news headlines in 2-3 sentences: {raw_news}")
    elif any(phrase in command for phrase in ["summarize tech news", "tech news summary"]):
        raw_news = get_tech_news()
        response = ask_jarvis(f"Summarize these tech news headlines in 2-3 sentences: {raw_news}")

    # Math Solver with Steps
    elif any(phrase in command for phrase in ["solve", "math problem", "calculate step"]):
        query = command.replace("solve", "").replace("math problem", "").replace("calculate step", "").strip()
        if query:
            # Get answer from Wolfram
            wolfram_result = ask_wolfram(query)
            # Get steps from AI
            steps = ask_jarvis(f"Explain how to solve this step by step: {query}. Be brief!")
            response = f"{wolfram_result} Here are the steps Sir! {steps}"
        else:
            response = "What would you like me to solve Sir?"

    # Supervised ML
    elif any(phrase in command for phrase in ["train jarvis", "learn my habits", "train model"]):
        response = train_model()
    elif any(phrase in command for phrase in ["predict my command", "what will i ask", "guess my command"]):
        response = predict_next_command()
    elif any(phrase in command for phrase in ["my usage", "usage stats", "how much i use"]):
        response = get_usage_stats()

    # Unsupervised ML
    elif any(phrase in command for phrase in ["find patterns", "analyze patterns", "my patterns"]):
        response = find_patterns()
    elif any(phrase in command for phrase in ["routine suggestion", "what should i do now", "suggest routine"]):
        response = get_routine_suggestion()
    elif any(phrase in command for phrase in ["peak hours", "when do i use jarvis", "my peak time"]):
        response = analyze_peak_hours()

    # Predictive Commands
    elif any(phrase in command for phrase in ["predict", "what should i do", "suggest command"]):
        response = get_proactive_suggestion() or "No predictions available yet Sir! Keep using JARVIS!"
    elif any(phrase in command for phrase in ["morning briefing", "daily briefing", "brief me"]):
        suggestion = get_morning_briefing_suggestion()
        if suggestion:
            response = suggestion
        else:
            response = ask_jarvis(command)

    # Anomaly Detection
    elif any(phrase in command for phrase in ["anomaly check", "system check", "anything unusual"]):
        response = run_anomaly_check()
    elif any(phrase in command for phrase in ["system anomaly", "hardware check"]):
        response = detect_system_anomaly() or "All systems normal Sir!"
    elif any(phrase in command for phrase in ["usage anomaly", "unusual activity"]):
        response = detect_usage_anomaly() or "No unusual activity Sir!"

    # Reinforcement Learning Feedback
    elif any(phrase in command for phrase in ["good job", "well done", "that was great", "perfect", "excellent"]):
        response = positive_feedback(command, "previous response")
    elif any(phrase in command for phrase in ["that was wrong", "bad response", "incorrect", "wrong answer"]):
        response = negative_feedback(command, "previous response")
    elif any(phrase in command for phrase in ["jarvis performance", "your accuracy", "how well are you doing"]):
        response = get_rl_stats()

    # Trivia & Quiz
    elif any(phrase in command for phrase in ["trivia question", "quiz question", "ask me a question"]):
        response = get_trivia_question("general")
    elif any(phrase in command for phrase in ["science question", "science trivia"]):
        response = get_trivia_question("science")
    elif any(phrase in command for phrase in ["history question", "history trivia"]):
        response = get_trivia_question("history")
    elif any(phrase in command for phrase in ["sports question", "sports trivia"]):
        response = get_trivia_question("sports")
    elif any(phrase in command for phrase in ["bollywood question", "bollywood trivia"]):
        response = get_bollywood_question()
    elif any(phrase in command for phrase in ["cricket question", "cricket trivia"]):
        response = get_cricket_question()
    elif any(phrase in command for phrase in ["my answer is", "the answer is", "i think it is"]):
        answer = command.replace("my answer is", "").replace("the answer is", "").replace("i think it is", "").strip()
        response = check_answer(answer)
    elif any(phrase in command for phrase in ["quiz score", "my score", "how many correct"]):
        response = get_quiz_score()
    elif any(phrase in command for phrase in ["reset quiz", "new game", "start over"]):
        response = reset_quiz()

    # Story Telling Mode
    elif any(phrase in command for phrase in ["tell me a story", "tell a story", "story time"]):
        response = ask_jarvis("Tell me a short interesting story in 4-5 sentences in JARVIS style!")
    elif any(phrase in command for phrase in ["bedtime story", "sleep story", "story to sleep"]):
        response = ask_jarvis("Tell me a short calming bedtime story in 4-5 sentences!")
    elif "story about" in command:
        topic = command.replace("story about", "").strip()
        response = ask_jarvis(f"Tell me a short interesting story about {topic} in 4-5 sentences!")
    elif "horror story" in command:
        response = ask_jarvis("Tell me a short spooky horror story in 4-5 sentences!")
    elif "funny story" in command:
        response = ask_jarvis("Tell me a short funny story in 4-5 sentences!")
    elif "motivational story" in command:
        response = ask_jarvis("Tell me a short motivational story in 4-5 sentences!")
    elif "continue the story" in command or "continue story" in command:
        response = ask_jarvis("Continue the story from where we left off!")

    # Movie Recommendations
    elif any(phrase in command for phrase in ["recommend a movie", "suggest a movie", "what movie should i watch"]):
        response = ask_jarvis("Recommend 3 great movies to watch right now with brief descriptions! Be concise!")
    elif any(phrase in command for phrase in ["bollywood movie", "hindi movie", "recommend bollywood"]):
        response = ask_jarvis("Recommend 3 great Bollywood movies with brief descriptions! Be concise!")
    elif any(phrase in command for phrase in ["hollywood movie", "english movie", "recommend hollywood"]):
        response = ask_jarvis("Recommend 3 great Hollywood movies with brief descriptions! Be concise!")
    elif "action movie" in command:
        response = ask_jarvis("Recommend 3 great action movies with brief descriptions!")
    elif "comedy movie" in command:
        response = ask_jarvis("Recommend 3 great comedy movies with brief descriptions!")
    elif "horror movie" in command:
        response = ask_jarvis("Recommend 3 great horror movies with brief descriptions!")
    elif "romantic movie" in command:
        response = ask_jarvis("Recommend 3 great romantic movies with brief descriptions!")
    elif "thriller movie" in command:
        response = ask_jarvis("Recommend 3 great thriller movies with brief descriptions!")
    elif "sci fi movie" in command or "science fiction movie" in command:
        response = ask_jarvis("Recommend 3 great sci-fi movies with brief descriptions!")
    elif "animated movie" in command or "cartoon movie" in command:
        response = ask_jarvis("Recommend 3 great animated movies with brief descriptions!")

    # Sports Live Scores
    elif any(phrase in command for phrase in ["cricket score", "cricket match", "live cricket"]):
        response = get_cricket_score()
    elif any(phrase in command for phrase in ["ipl score", "ipl match", "ipl today"]):
        response = get_ipl_score()
    elif any(phrase in command for phrase in ["football score", "soccer score", "football match"]):
        response = get_football_score()
    elif any(phrase in command for phrase in ["sports news", "latest sports"]):
        response = get_sports_news()
    elif any(phrase in command for phrase in ["match schedule", "upcoming matches", "cricket schedule"]):
        response = get_match_schedule()

    # Recipe Suggester
    elif any(phrase in command for phrase in ["suggest recipe", "what to cook", "recipe for"]):
        query = command.replace("suggest recipe", "").replace("what to cook", "").replace("recipe for", "").strip()
        if query:
            response = ask_jarvis(f"Give me a simple recipe for {query} with ingredients and steps! Be concise!")
        else:
            response = ask_jarvis("Suggest 3 easy recipes I can cook today! Be concise!")
    elif any(phrase in command for phrase in ["indian recipe", "desi recipe", "hindi recipe"]):
        response = ask_jarvis("Suggest 3 easy Indian recipes with brief descriptions! Be concise!")
    elif "cook with" in command:
        ingredients = command.replace("cook with", "").replace("what can i", "").strip()
        response = ask_jarvis(f"What can I cook with {ingredients}? Suggest 2-3 simple recipes!")
    elif any(phrase in command for phrase in ["breakfast recipe", "what to make for breakfast"]):
        response = ask_jarvis("Suggest 3 quick breakfast recipes! Be concise!")
    elif any(phrase in command for phrase in ["lunch recipe", "what to make for lunch"]):
        response = ask_jarvis("Suggest 3 quick lunch recipes! Be concise!")
    elif any(phrase in command for phrase in ["dinner recipe", "what to make for dinner"]):
        response = ask_jarvis("Suggest 3 quick dinner recipes! Be concise!")
    elif any(phrase in command for phrase in ["healthy recipe", "diet recipe"]):
        response = ask_jarvis("Suggest 3 healthy recipes! Be concise!")
    elif any(phrase in command for phrase in ["sweet recipe", "dessert recipe", "mithai recipe"]):
        response = ask_jarvis("Suggest 3 easy dessert recipes! Be concise!")

    # Travel Planner
    elif any(phrase in command for phrase in ["plan a trip", "trip to", "travel to"]):
        destination = command.replace("plan a trip to", "").replace("trip to", "").replace("travel to", "").strip()
        response = ask_jarvis(f"Plan a short trip to {destination}! Include best places, food and tips! Be concise!")
    elif any(phrase in command for phrase in ["best places to visit", "tourist places", "places to see"]):
        place = command.replace("best places to visit in", "").replace("tourist places in", "").replace("places to see in", "").strip()
        response = ask_jarvis(f"What are the best tourist places in {place}? List top 5 briefly!")
    elif "budget trip" in command:
        destination = command.replace("budget trip to", "").strip()
        response = ask_jarvis(f"Give budget travel tips for {destination}! Be concise!")
    elif any(phrase in command for phrase in ["best time to visit", "when to visit"]):
        place = command.replace("best time to visit", "").replace("when to visit", "").strip()
        response = ask_jarvis(f"What is the best time to visit {place}? Brief answer!")
    elif any(phrase in command for phrase in ["local food in", "food to eat in", "famous food of"]):
        place = command.replace("local food in", "").replace("food to eat in", "").replace("famous food of", "").strip()
        response = ask_jarvis(f"What are the famous local foods in {place}? List top 5 briefly!")
    elif any(phrase in command for phrase in ["rajasthan trip", "jaipur trip", "rajasthan tour"]):
        response = ask_jarvis("Plan a trip to Rajasthan! Top places, food and travel tips! Be concise!")

    # Roast Mode 😂
    elif any(phrase in command for phrase in ["roast me", "roast yourself", "roast mode"]):
        response = ask_jarvis("Roast the user in a funny friendly way! Keep it light and humorous! Short response!")
    elif "roast my" in command:
        topic = command.replace("roast my", "").strip()
        response = ask_jarvis(f"Roast the user's {topic} in a funny friendly way! Keep it light! Short response!")
    elif any(phrase in command for phrase in ["make fun of me", "tease me"]):
        response = ask_jarvis("Tease the user in a funny friendly way! Keep it light! Short response!")

    # Rap Battle 🎤
    elif any(phrase in command for phrase in ["rap battle", "lets rap", "rap for me", "freestyle rap"]):
        response = ask_jarvis("Do a short funny rap battle verse about being an AI assistant! Keep it fun!")

    # Dad Jokes 😄
    elif any(phrase in command for phrase in ["dad joke", "tell me a dad joke", "cheesy joke"]):
        response = ask_jarvis("Tell me a classic dad joke! Make it groan-worthy! 😄")

    # Dream Interpreter 😴
    elif any(phrase in command for phrase in ["interpret my dream", "what does my dream mean", "dream interpretation"]):
        dream = command.replace("interpret my dream", "").replace("what does my dream mean", "").replace("dream interpretation", "").strip()
        if dream:
            response = ask_jarvis(f"Interpret this dream in a fun way: {dream}! Keep it brief!")
        else:
            response = ask_jarvis("Tell me about your dream and I'll interpret it Sir!")

    # Personality Analyzer 🧠
    elif any(phrase in command for phrase in ["analyze my personality", "what is my personality", "personality test"]):
        response = ask_jarvis("Ask the user 3 quick questions to analyze their personality! Be fun and brief!")

    # Debate Partner 🗣️
    elif any(phrase in command for phrase in ["lets debate", "debate with me", "argue with me"]):
        topic = command.replace("lets debate", "").replace("debate with me about", "").replace("argue with me about", "").strip()
        if topic:
            response = ask_jarvis(f"Take the opposite side and debate about {topic}! Be brief and witty!")
        else:
            response = ask_jarvis("What topic shall we debate Sir?")

    # Motivational Coach 💪
    elif any(phrase in command for phrase in ["motivate me", "i need motivation", "inspire me", "give me energy"]):
        response = ask_jarvis("Give a powerful short motivational speech in JARVIS style! Be inspiring!")

    # Meditation Guide 🧘
    elif any(phrase in command for phrase in ["meditation", "help me meditate", "calm me down", "breathing exercise"]):
        response = ask_jarvis("Guide me through a brief 1 minute meditation or breathing exercise! Be calming!")

    # Gaming Assistant 🎮
    elif any(phrase in command for phrase in ["gaming tips", "game tips", "how to play"]):
        game = command.replace("gaming tips for", "").replace("game tips for", "").replace("how to play", "").strip()
        response = ask_jarvis(f"Give 5 pro gaming tips for {game}! Be concise!")
    elif any(phrase in command for phrase in ["recommend games", "best games", "suggest games"]):
        response = ask_jarvis("Recommend 5 best games to play right now! Include mobile and PC! Be concise!")
    elif any(phrase in command for phrase in ["gaming news", "latest games", "new games"]):
        response = ask_jarvis("What are the latest gaming news and new game releases? Be brief!")
    elif any(phrase in command for phrase in ["pubg tips", "pubg strategy"]):
        response = ask_jarvis("Give 5 pro PUBG tips and strategies! Be concise!")
    elif any(phrase in command for phrase in ["free fire tips", "freefire tips"]):
        response = ask_jarvis("Give 5 pro Free Fire tips and strategies! Be concise!")
    elif any(phrase in command for phrase in ["minecraft tips", "minecraft guide"]):
        response = ask_jarvis("Give 5 helpful Minecraft tips for beginners! Be concise!")
    elif any(phrase in command for phrase in ["valorant tips", "valorant guide"]):
        response = ask_jarvis("Give 5 pro Valorant tips and strategies! Be concise!")

    # Meme Generator 😂
    elif any(phrase in command for phrase in ["generate meme", "make a meme", "create meme"]):
        topic = command.replace("generate meme", "").replace("make a meme", "").replace("create meme", "").replace("about", "").strip()
        if topic:
            response = ask_jarvis(f"Create a funny meme idea about {topic}! Give meme format with top text and bottom text!")
        else:
            response = ask_jarvis("Create a random funny meme idea! Give meme format with top text and bottom text!")
    elif "meme about" in command:
        topic = command.replace("meme about", "").strip()
        response = ask_jarvis(f"Create a funny meme about {topic}! Give top text and bottom text!")
    elif any(phrase in command for phrase in ["coding meme", "programmer meme"]):
        response = ask_jarvis("Create a funny programmer/coding meme! Give top text and bottom text!")
    elif any(phrase in command for phrase in ["monday meme", "work meme", "office meme"]):
        response = ask_jarvis("Create a funny Monday/work meme! Give top text and bottom text!")

    # Study Planner 📚
    elif any(phrase in command for phrase in ["study plan", "create study schedule", "help me study"]):
        subject = command.replace("study plan for", "").replace("create study schedule for", "").replace("help me study", "").strip()
        if subject:
            response = ask_jarvis(f"Create a simple study plan for {subject}! Include time slots and topics! Be concise!")
        else:
            response = ask_jarvis("Create a general daily study plan! Include time slots! Be concise!")
    elif any(phrase in command for phrase in ["how to study", "study tips", "study techniques"]):
        response = ask_jarvis("Give 5 effective study tips and techniques! Be concise!")
    elif any(phrase in command for phrase in ["pomodoro", "pomodoro timer", "study timer"]):
        response = ask_jarvis("Explain the Pomodoro technique and how to use it for studying! Be brief!")

    # Assignment Tracker 📝
    elif any(phrase in command for phrase in ["track assignment", "add assignment", "my assignments"]):
        response = ask_jarvis("Help me track my assignments! Ask me about my pending assignments and deadlines!")

    # Exam Countdown ⏰
    elif any(phrase in command for phrase in ["exam countdown", "days until exam", "how many days for exam"]):
        exam = command.replace("exam countdown for", "").replace("days until", "").replace("how many days for", "").strip()
        response = ask_jarvis(f"Help me calculate and plan for my {exam} exam! Ask about exam date and create countdown!")

    # Formula Reference 🔢
    elif any(phrase in command for phrase in ["formula for", "physics formula", "math formula", "chemistry formula"]):
        topic = command.replace("formula for", "").replace("physics formula for", "").replace("math formula for", "").replace("chemistry formula for", "").strip()
        response = ask_jarvis(f"Give me the formula for {topic} with brief explanation! Be concise!")

    # YouTube Lecture Finder 🎥
    elif any(phrase in command for phrase in ["find lecture", "youtube lecture", "study video"]):
        topic = command.replace("find lecture on", "").replace("youtube lecture on", "").replace("study video on", "").strip()
        from backend.apis.youtube_music import search_youtube
        response = search_youtube(f"{topic} lecture tutorial")

    # Doubt Solver 🤔
    elif any(phrase in command for phrase in ["solve my doubt", "i have a doubt", "explain this concept"]):
        doubt = command.replace("solve my doubt", "").replace("i have a doubt about", "").replace("explain this concept", "").strip()
        if doubt:
            response = ask_jarvis(f"Explain this concept clearly: {doubt}! Use simple language!")
        else:
            response = "What is your doubt Sir? Please tell me!"

    # GK Quiz 🌍
    elif any(phrase in command for phrase in ["gk question", "general knowledge", "gk quiz"]):
        response = ask_jarvis("Ask me a General Knowledge question with 4 options for competitive exam preparation!")

    # Resume Builder 📄
    elif any(phrase in command for phrase in ["build resume", "create resume", "help with resume", "resume tips"]):
        response = ask_jarvis("Give tips for building a strong resume for freshers in 2026! Be concise!")
    elif any(phrase in command for phrase in ["resume for developer", "developer resume", "tech resume"]):
        response = ask_jarvis("Give tips for building a strong developer/tech resume! Key sections and tips! Be concise!")

    # LinkedIn Tips 💼
    elif any(phrase in command for phrase in ["linkedin tips", "improve linkedin", "linkedin profile"]):
        response = ask_jarvis("Give 5 tips to improve LinkedIn profile for better job opportunities! Be concise!")

    # Job Search 🔍
    elif any(phrase in command for phrase in ["find job", "job search", "how to find job", "job hunting tips"]):
        response = ask_jarvis("Give 5 effective job search tips for freshers in India 2026! Be concise!")
    elif any(phrase in command for phrase in ["jobs in jaipur", "jaipur jobs", "jobs near me"]):
        response = ask_jarvis("What are the best job opportunities in Jaipur India? Give brief overview!")

    # Interview Preparation 🎯
    elif any(phrase in command for phrase in ["interview tips", "prepare for interview", "interview questions"]):
        response = ask_jarvis("Give 5 important interview tips for freshers! Be concise!")
    elif any(phrase in command for phrase in ["technical interview", "coding interview", "tech interview"]):
        response = ask_jarvis("Give 5 tips for cracking technical interviews! Include DSA and system design tips! Be concise!")
    elif any(phrase in command for phrase in ["hr interview", "hr questions", "behavioral interview"]):
        response = ask_jarvis("Give 5 common HR interview questions with brief answers! Be concise!")

    # Freelance Tracker 💰
    elif any(phrase in command for phrase in ["freelance tips", "how to freelance", "start freelancing"]):
        response = ask_jarvis("Give 5 tips to start freelancing as a developer in India! Be concise!")

    # Project Deadline Manager 📅
    elif any(phrase in command for phrase in ["manage deadline", "project deadline", "deadline tips"]):
        response = ask_jarvis("Give 5 tips to manage project deadlines effectively! Be concise!")

    # Business Ideas 💡
    elif any(phrase in command for phrase in ["business idea", "startup idea", "give me business idea"]):
        response = ask_jarvis("Give 3 innovative business ideas for young entrepreneurs in India 2026! Be concise!")
    elif any(phrase in command for phrase in ["business name", "suggest business name", "company name"]):
        topic = command.replace("business name for", "").replace("suggest business name for", "").replace("company name for", "").strip()
        if topic:
            response = ask_jarvis(f"Suggest 5 creative business names for a {topic} business! Be concise!")
        else:
            response = ask_jarvis("Suggest 5 creative and catchy business names! Be concise!")

    # Invoice Generator 📋
    elif any(phrase in command for phrase in ["create invoice", "generate invoice", "invoice template"]):
        response = ask_jarvis("Give me a simple invoice template format for freelancers! Be concise!")

    # Logo Ideas 🎨
    elif any(phrase in command for phrase in ["logo idea", "suggest logo", "logo design idea"]):
        business = command.replace("logo idea for", "").replace("suggest logo for", "").replace("logo design idea for", "").strip()
        if business:
            response = ask_jarvis(f"Suggest 3 creative logo design ideas for {business}! Describe colors shapes and style! Be concise!")
        else:
            response = ask_jarvis("Suggest 3 creative logo design concepts! Describe colors shapes and style! Be concise!")

    # Developer Tools 💻
    elif any(phrase in command for phrase in ["git commands", "git help", "git tips"]):
        response = ask_jarvis("Give 10 most useful Git commands with brief explanations! Be concise!")
    elif any(phrase in command for phrase in ["regex help", "regular expression", "regex pattern"]):
        topic = command.replace("regex help for", "").replace("regular expression for", "").replace("regex pattern for", "").strip()
        if topic:
            response = ask_jarvis(f"Give regex pattern for {topic} with explanation! Be concise!")
        else:
            response = ask_jarvis("Give 5 most useful regex patterns with examples! Be concise!")
    elif any(phrase in command for phrase in ["api testing", "test api", "postman tips"]):
        response = ask_jarvis("Give 5 tips for API testing using Postman or similar tools! Be concise!")
    elif any(phrase in command for phrase in ["database query", "sql help", "sql query"]):
        topic = command.replace("database query for", "").replace("sql help for", "").replace("sql query for", "").strip()
        if topic:
            response = ask_jarvis(f"Write SQL query for {topic} with explanation! Be concise!")
        else:
            response = ask_jarvis("Give 5 most useful SQL queries with examples! Be concise!")
    elif any(phrase in command for phrase in ["docker commands", "docker help", "docker tips"]):
        response = ask_jarvis("Give 10 most useful Docker commands with brief explanations! Be concise!")
    elif any(phrase in command for phrase in ["color code", "hex code", "color converter"]):
        color = command.replace("color code for", "").replace("hex code for", "").strip()
        if color:
            response = ask_jarvis(f"Give hex code and RGB values for {color} color! Be concise!")
        else:
            response = ask_jarvis("Give hex codes for 10 common colors! Be concise!")
    elif any(phrase in command for phrase in ["format json", "json formatter", "json help"]):
        response = ask_jarvis("Explain JSON formatting and give an example of well formatted JSON! Be concise!")
    elif any(phrase in command for phrase in ["base64 encode", "base64 decode", "base64 help"]):
        response = ask_jarvis("Explain Base64 encoding and give examples! Be concise!")
    elif any(phrase in command for phrase in ["generate password", "strong password", "password generator"]):
        response = ask_jarvis("Generate 3 strong random passwords with different complexity levels! Be concise!")

    # Vocabulary Builder 📚
    elif any(phrase in command for phrase in ["word of the day", "new word", "vocabulary"]):
        response = ask_jarvis("Give me an interesting English word with meaning, pronunciation and example sentence! Be concise!")
    elif any(phrase in command for phrase in ["improve vocabulary", "vocabulary tips"]):
        response = ask_jarvis("Give 5 tips to improve English vocabulary! Be concise!")

    # Speed Reading 📖
    elif any(phrase in command for phrase in ["speed reading", "read faster", "reading tips"]):
        response = ask_jarvis("Give 5 speed reading techniques to read faster! Be concise!")

    # Memory Techniques 🧠
    elif any(phrase in command for phrase in ["memory techniques", "improve memory", "memorize faster"]):
        response = ask_jarvis("Give 5 powerful memory techniques used by experts! Be concise!")

    # Mind Mapping 🗺️
    elif any(phrase in command for phrase in ["mind map", "mind mapping", "create mind map"]):
        topic = command.replace("mind map for", "").replace("mind mapping for", "").replace("create mind map for", "").strip()
        if topic:
            response = ask_jarvis(f"Create a simple mind map structure for {topic}! Be concise!")
        else:
            response = ask_jarvis("Explain mind mapping and how to create one! Be concise!")

    # Note Taking 📝
    elif any(phrase in command for phrase in ["note taking", "how to take notes", "note tips"]):
        response = ask_jarvis("Give 5 effective note taking strategies for students! Be concise!")

    # Focus Techniques 🎯
    elif any(phrase in command for phrase in ["focus tips", "how to focus", "concentration tips"]):
        response = ask_jarvis("Give 5 powerful techniques to improve focus and concentration! Be concise!")

    # Learning Roadmaps 🗺️
    elif any(phrase in command for phrase in ["learning roadmap", "how to learn", "roadmap for"]):
        topic = command.replace("learning roadmap for", "").replace("how to learn", "").replace("roadmap for", "").strip()
        if topic:
            response = ask_jarvis(f"Give a complete learning roadmap for {topic}! Include steps and resources! Be concise!")
        else:
            response = ask_jarvis("Give a learning roadmap for becoming a full stack developer! Be concise!")

    # Book Recommendations 📚
    elif any(phrase in command for phrase in ["book recommendation", "suggest a book", "what book should i read"]):
        genre = command.replace("book recommendation for", "").replace("suggest a book on", "").strip()
        if genre:
            response = ask_jarvis(f"Recommend 3 must read books on {genre}! Brief descriptions! Be concise!")
        else:
            response = ask_jarvis("Recommend 5 must read books for self improvement! Brief descriptions! Be concise!")

    # Course Recommendations 🎓
    elif any(phrase in command for phrase in ["course recommendation", "suggest a course", "online course"]):
        topic = command.replace("course recommendation for", "").replace("suggest a course on", "").replace("online course for", "").strip()
        if topic:
            response = ask_jarvis(f"Recommend 3 best online courses for {topic}! Include platforms! Be concise!")
        else:
            response = ask_jarvis("Recommend 5 best online courses for developers! Include platforms! Be concise!")

    # BMI Calculator ⚖️
    elif any(phrase in command for phrase in ["bmi", "calculate bmi", "body mass index"]):
        response = ask_jarvis("Explain BMI calculation and give BMI ranges! Also ask for height and weight to calculate!")
    elif "my bmi is" in command or "bmi calculate" in command:
        details = command.replace("my bmi is", "").replace("bmi calculate", "").strip()
        response = ask_jarvis(f"Calculate BMI and give health advice for: {details}! Be concise!")

    # Calorie Counter 🍎
    elif any(phrase in command for phrase in ["calories in", "calorie count", "how many calories"]):
        food = command.replace("calories in", "").replace("calorie count for", "").replace("how many calories in", "").strip()
        if food:
            response = ask_jarvis(f"How many calories in {food}? Give approximate values! Be concise!")
        else:
            response = ask_jarvis("Give calorie counts for 10 common Indian foods! Be concise!")

    # Water Intake 💧
    elif any(phrase in command for phrase in ["water intake", "how much water", "daily water"]):
        response = ask_jarvis("How much water should I drink daily? Give tips for staying hydrated! Be concise!")
    elif any(phrase in command for phrase in ["remind water", "water reminder"]):
        response = "I'll remind you to drink water every hour Sir! Stay hydrated! 💧"

    # Sleep Tracker 😴
    elif any(phrase in command for phrase in ["sleep tips", "improve sleep", "sleep better"]):
        response = ask_jarvis("Give 5 tips for better sleep quality! Be concise!")
    elif any(phrase in command for phrase in ["how many hours sleep", "sleep duration"]):
        response = ask_jarvis("How many hours of sleep do I need? Give age based recommendations! Be concise!")

    # Medicine Reminder 💊
    elif any(phrase in command for phrase in ["medicine reminder", "remind medicine", "medication reminder"]):
        medicine = command.replace("medicine reminder for", "").replace("remind medicine", "").replace("medication reminder for", "").strip()
        if medicine:
            response = f"Reminder set for {medicine} Sir! Please set the time using your phone alarm too!"
        else:
            response = "Please specify medicine name Sir! Example: Medicine reminder for Paracetamol!"

    # Eye Strain Reminder 👁️
    elif any(phrase in command for phrase in ["eye strain", "eye reminder", "20 20 20 rule"]):
        response = ask_jarvis("Explain the 20-20-20 rule for eye strain prevention! Be concise!")
    elif any(phrase in command for phrase in ["remind eyes", "eye break reminder"]):
        response = "I'll remind you every 20 minutes to look away from screen Sir! 👁️"

    # Posture Reminder 🧘
    elif any(phrase in command for phrase in ["posture tips", "sitting posture", "posture reminder"]):
        response = ask_jarvis("Give 5 tips for maintaining good posture while working! Be concise!")

    # Step Counter Tips 👟
    elif any(phrase in command for phrase in ["step counter", "daily steps", "how many steps"]):
        response = ask_jarvis("How many steps should I walk daily? Give tips for increasing daily steps! Be concise!")

    # Yoga Poses 🧘
    elif any(phrase in command for phrase in ["yoga poses", "yoga tips", "beginner yoga"]):
        response = ask_jarvis("Give 5 beginner yoga poses with brief descriptions and benefits! Be concise!")
    elif any(phrase in command for phrase in ["morning yoga", "yoga routine"]):
        response = ask_jarvis("Give a simple 10 minute morning yoga routine! Be concise!")

    # Mental Health 🧠
    elif any(phrase in command for phrase in ["mental health", "stress relief", "anxiety tips"]):
        response = ask_jarvis("Give 5 tips for maintaining good mental health and reducing stress! Be concise!")
    elif any(phrase in command for phrase in ["i am stressed", "feeling anxious", "mental health check"]):
        response = ask_jarvis("Boss seems stressed! Give calming advice and mental health tips in JARVIS style! Be caring!")

    # Outfit Suggester 👔
    elif any(phrase in command for phrase in ["what to wear", "outfit suggestion", "suggest outfit"]):
        response = ask_jarvis("Suggest outfit based on Jaipur weather today! It's usually hot! Be concise!")
    elif "outfit for" in command:
        occasion = command.replace("outfit for", "").strip()
        response = ask_jarvis(f"Suggest outfit for {occasion}! Be concise!")

    # Gift Ideas 🎁
    elif any(phrase in command for phrase in ["gift idea", "suggest gift", "what to gift"]):
        person = command.replace("gift idea for", "").replace("suggest gift for", "").replace("what to gift", "").strip()
        if person:
            response = ask_jarvis(f"Suggest 5 gift ideas for {person}! Different budget options! Be concise!")
        else:
            response = ask_jarvis("Suggest 5 unique gift ideas for different occasions! Be concise!")

    # Party Planner 🎉
    elif any(phrase in command for phrase in ["plan party", "party ideas", "party planner"]):
        occasion = command.replace("plan party for", "").replace("party ideas for", "").strip()
        if occasion:
            response = ask_jarvis(f"Give party planning ideas for {occasion}! Include decorations food and activities! Be concise!")
        else:
            response = ask_jarvis("Give general party planning tips and ideas! Be concise!")

    # Budget Planner 💰
    elif any(phrase in command for phrase in ["budget plan", "manage budget", "monthly budget"]):
        response = ask_jarvis("Give a simple monthly budget plan for a young professional in India! Be concise!")
    elif "budget for" in command:
        item = command.replace("budget for", "").strip()
        response = ask_jarvis(f"Give budget planning tips for {item}! Be concise!")

    # Savings Tips 💵
    elif any(phrase in command for phrase in ["savings tips", "how to save money", "save money"]):
        response = ask_jarvis("Give 5 practical money saving tips for Indians! Be concise!")

    # Investment Basics 📈
    elif any(phrase in command for phrase in ["investment tips", "how to invest", "investment basics"]):
        response = ask_jarvis("Give basic investment tips for beginners in India! Include SIP, FD, stocks! Be concise!")
    elif any(phrase in command for phrase in ["mutual funds", "sip investment", "stock market basics"]):
        response = ask_jarvis("Explain mutual funds and SIP investment for beginners in India! Be concise!")

    # Insurance Tips 🛡️
    elif any(phrase in command for phrase in ["insurance tips", "health insurance", "life insurance"]):
        response = ask_jarvis("Give basic insurance tips for young Indians! Include health and life insurance! Be concise!")

    # Relationship Advice 💕
    elif any(phrase in command for phrase in ["relationship advice", "relationship tips", "love advice"]):
        response = ask_jarvis("Give 5 tips for maintaining healthy relationships! Be concise and wise!")

    # Productivity Hacks ⚡
    elif any(phrase in command for phrase in ["productivity hacks", "be more productive", "productivity tips"]):
        response = ask_jarvis("Give 5 powerful productivity hacks used by successful people! Be concise!")
    elif any(phrase in command for phrase in ["morning routine", "daily routine", "productive routine"]):
        response = ask_jarvis("Give a productive morning routine for maximum efficiency! Be concise!")

    # India Specific 🇮🇳
    elif any(phrase in command for phrase in ["gold price", "silver price", "metal price"]):
        response = get_gold_silver_price()
    elif any(phrase in command for phrase in ["petrol price", "diesel price", "fuel price"]):
        response = get_petrol_price()
    elif any(phrase in command for phrase in ["aqi", "air quality", "pollution level"]):
        response = get_aqi()
    elif any(phrase in command for phrase in ["train status", "train number", "check train"]):
        train_no = command.replace("train status", "").replace("train number", "").replace("check train", "").strip()
        response = get_train_status(train_no)
    elif any(phrase in command for phrase in ["bollywood news", "film news", "cinema news"]):
        response = get_bollywood_news()
    elif any(phrase in command for phrase in ["jaipur news", "local news", "rajasthan news"]):
        response = get_local_news_jaipur()
    elif any(phrase in command for phrase in ["hindu calendar", "aaj ka panchang", "tithi today"]):
        response = get_hindu_calendar()
    elif any(phrase in command for phrase in ["upcoming festivals", "hindu festival", "festival calendar"]):
        response = get_festival_info()
    elif any(phrase in command for phrase in ["upi tips", "upi safety", "payment tips"]):
        response = get_upi_tips()
    elif any(phrase in command for phrase in ["indian stock", "sensex", "nifty", "share market"]):
        response = get_indian_stock_market()

    # QR Code Generator 📱
    elif any(phrase in command for phrase in ["generate qr", "create qr", "qr code"]):
        data = command.replace("generate qr for", "").replace("create qr for", "").replace("qr code for", "").strip()
        if data:
            import qrcode
            import os
            qr = qrcode.make(data)
            qr_path = "E:/JARVIS/screenshots/qr_code.png"
            qr.save(qr_path)
            os.startfile(qr_path)
            response = f"QR code generated and opened Sir!"
        else:
            response = "Please specify what to encode Sir! Example: Generate QR for google.com"

    # URL Shortener 🔗
    elif any(phrase in command for phrase in ["shorten url", "short link", "url shortener"]):
        url = command.replace("shorten url", "").replace("short link for", "").replace("url shortener for", "").strip()
        if url:
            try:
                import requests
                response_api = requests.get(f"https://tinyurl.com/api-create.php?url={url}")
                short_url = response_api.text
                response = f"Shortened URL Sir! {short_url}"
            except:
                response = "Could not shorten URL Sir!"
        else:
            response = "Please provide URL Sir!"

    # Word Counter 📝
    elif any(phrase in command for phrase in ["count words", "word count", "count characters"]):
        text = command.replace("count words in", "").replace("word count of", "").replace("count characters in", "").strip()
        if text:
            words = len(text.split())
            chars = len(text)
            response = f"Word count Sir! Words: {words}, Characters: {chars}!"
        else:
            response = "Please provide text to count Sir!"

    # Text Summarizer 📄
    elif any(phrase in command for phrase in ["summarize this", "summarize text", "text summary"]):
        text = command.replace("summarize this", "").replace("summarize text", "").replace("text summary", "").strip()
        if text:
            response = ask_jarvis(f"Summarize this text in 2-3 sentences: {text}")
        else:
            response = "Please provide text to summarize Sir!"

    # Grammar Checker ✅
    elif any(phrase in command for phrase in ["check grammar", "grammar check", "fix grammar"]):
        text = command.replace("check grammar", "").replace("grammar check", "").replace("fix grammar of", "").strip()
        if text:
            response = ask_jarvis(f"Check and fix grammar in this text: {text}! Show corrected version!")
        else:
            response = "Please provide text to check Sir!"

    # Spell Checker 🔤
    elif any(phrase in command for phrase in ["check spelling", "spell check", "fix spelling"]):
        text = command.replace("check spelling", "").replace("spell check", "").replace("fix spelling of", "").strip()
        if text:
            response = ask_jarvis(f"Check and fix spelling in this text: {text}! Show corrected version!")
        else:
            response = "Please provide text to check Sir!"

    # Text to Bullet Points 📋
    elif any(phrase in command for phrase in ["bullet points", "convert to bullets", "make bullet points"]):
        text = command.replace("bullet points from", "").replace("convert to bullets", "").replace("make bullet points from", "").strip()
        if text:
            response = ask_jarvis(f"Convert this text to bullet points: {text}! Be concise!")
        else:
            response = "Please provide text to convert Sir!"

    # Email Draft Assistant 📧
    elif any(phrase in command for phrase in ["draft email", "write email", "email template"]):
        topic = command.replace("draft email for", "").replace("write email for", "").replace("email template for", "").strip()
        if topic:
            response = ask_jarvis(f"Write a professional email for {topic}! Include subject and body! Be concise!")
        else:
            response = ask_jarvis("Write a professional email template! Be concise!")

    # Meeting Summarizer 📝
    elif any(phrase in command for phrase in ["summarize meeting", "meeting summary", "meeting notes"]):
        notes = command.replace("summarize meeting", "").replace("meeting summary", "").replace("meeting notes", "").strip()
        if notes:
            response = ask_jarvis(f"Summarize these meeting notes in bullet points: {notes}!")
        else:
            response = "Please provide meeting notes to summarize Sir!"

    # Unit Converter 📏
    elif any(phrase in command for phrase in ["convert km to miles", "km to miles"]):
        num = ''.join(filter(str.isdigit, command))
        if num:
            miles = round(int(num) * 0.621371, 2)
            response = f"{num} kilometers is {miles} miles Sir!"
        else:
            response = ask_jarvis(f"Convert units: {command}! Be concise!")
    elif any(phrase in command for phrase in ["convert miles to km", "miles to km"]):
        num = ''.join(filter(str.isdigit, command))
        if num:
            km = round(int(num) * 1.60934, 2)
            response = f"{num} miles is {km} kilometers Sir!"
        else:
            response = ask_jarvis(f"Convert units: {command}! Be concise!")
    elif any(phrase in command for phrase in ["convert kg to lbs", "kg to pounds"]):
        num = ''.join(filter(str.isdigit, command))
        if num:
            lbs = round(int(num) * 2.20462, 2)
            response = f"{num} kilograms is {lbs} pounds Sir!"
        else:
            response = ask_jarvis(f"Convert units: {command}! Be concise!")
    elif any(phrase in command for phrase in ["convert celsius to fahrenheit", "celsius to fahrenheit"]):
        num = ''.join(filter(str.isdigit, command))
        if num:
            fahrenheit = round((int(num) * 9/5) + 32, 2)
            response = f"{num}°C is {fahrenheit}°F Sir!"
        else:
            response = ask_jarvis(f"Convert temperature: {command}! Be concise!")
    elif "convert" in command and any(word in command for word in ["to", "into"]):
        response = ask_jarvis(f"Convert this: {command}! Give precise answer! Be concise!")

    # Age Calculator 🎂
    elif any(phrase in command for phrase in ["calculate age", "my age", "age calculator"]):
        dob = command.replace("calculate age for", "").replace("my age born on", "").replace("age calculator for", "").strip()
        if dob:
            response = ask_jarvis(f"Calculate age for someone born on {dob}! Give years months and days! Be concise!")
        else:
            response = "Please provide date of birth Sir!"

    # EMI Calculator 💰
    elif any(phrase in command for phrase in ["emi calculator", "calculate emi", "loan emi"]):
        details = command.replace("emi calculator for", "").replace("calculate emi for", "").replace("loan emi for", "").strip()
        if details:
            response = ask_jarvis(f"Calculate EMI for: {details}! Show monthly payment! Be concise!")
        else:
            response = ask_jarvis("Explain EMI calculation formula with example! Be concise!")

    # Tax Calculator 🧾
    elif any(phrase in command for phrase in ["tax calculator", "calculate tax", "income tax"]):
        income = command.replace("tax calculator for", "").replace("calculate tax for", "").replace("income tax for", "").strip()
        if income:
            response = ask_jarvis(f"Calculate Indian income tax for salary {income}! Use new tax regime! Be concise!")
        else:
            response = ask_jarvis("Explain Indian income tax slabs for 2026! Be concise!")

    # Tip Calculator 🍽️
    elif any(phrase in command for phrase in ["tip calculator", "calculate tip", "how much tip"]):
        amount = command.replace("tip calculator for", "").replace("calculate tip for", "").replace("how much tip for", "").strip()
        if amount:
            response = ask_jarvis(f"Calculate tip for bill amount {amount}! Show 10% 15% and 20% options! Be concise!")
        else:
            response = "Please provide bill amount Sir!"

    # Percentage Calculator 📊
    elif any(phrase in command for phrase in ["percentage of", "calculate percentage", "what percent"]):
        response = ask_jarvis(f"Calculate: {command}! Give precise answer! Be concise!")

    # Date Difference 📅
    elif any(phrase in command for phrase in ["date difference", "days between", "how many days between"]):
        dates = command.replace("date difference between", "").replace("days between", "").replace("how many days between", "").strip()
        response = ask_jarvis(f"Calculate the difference between these dates: {dates}! Be concise!")

    # Roman Numeral Converter 🔢
    elif any(phrase in command for phrase in ["roman numeral", "convert to roman", "roman number"]):
        num = command.replace("roman numeral for", "").replace("convert to roman", "").replace("roman number for", "").strip()
        if num:
            response = ask_jarvis(f"Convert {num} to Roman numerals! Be concise!")
        else:
            response = "Please provide a number Sir!"

    # Binary Converter 💻
    elif any(phrase in command for phrase in ["binary converter", "convert to binary", "decimal to binary"]):
        num = ''.join(filter(str.isdigit, command))
        if num:
            binary = bin(int(num))[2:]
            response = f"{num} in binary is {binary} Sir!"
        else:
            response = "Please provide a number Sir!"

    # Timezone Converter 🌍
    elif any(phrase in command for phrase in ["timezone", "time in", "convert timezone"]):
        location = command.replace("timezone for", "").replace("time in", "").replace("convert timezone to", "").strip()
        if location:
            response = ask_jarvis(f"What is the current time in {location}? Convert from IST! Be concise!")
        else:
            response = "Please provide location Sir!"

    # Password Strength Checker 🔐
    elif any(phrase in command for phrase in ["password strength", "check password", "is my password strong"]):
        password = command.replace("password strength of", "").replace("check password", "").replace("is my password strong", "").strip()
        if password:
            length = len(password)
            has_upper = any(c.isupper() for c in password)
            has_lower = any(c.islower() for c in password)
            has_digit = any(c.isdigit() for c in password)
            has_special = any(c in "!@#$%^&*()_+-=[]{}|;:,.<>?" for c in password)
            score = sum([length >= 8, has_upper, has_lower, has_digit, has_special])
            
            if score == 5:
                strength = "Very Strong 💪"
            elif score == 4:
                strength = "Strong ✅"
            elif score == 3:
                strength = "Medium ⚠️"
            elif score == 2:
                strength = "Weak ❌"
            else:
                strength = "Very Weak ☠️"
                
            response = f"Password strength Sir! Score: {score}/5 - {strength}!"
        else:
            response = "Please provide password to check Sir!"

    # VPN Recommendations 🛡️
    elif any(phrase in command for phrase in ["vpn recommendation", "best vpn", "vpn tips"]):
        response = ask_jarvis("Recommend 3 best free and paid VPNs for India! Brief comparison! Be concise!")

    # Online Safety Tips 🔒
    elif any(phrase in command for phrase in ["online safety", "internet safety", "stay safe online"]):
        response = ask_jarvis("Give 5 important online safety tips! Be concise!")

    # Phishing Detection 🎣
    elif any(phrase in command for phrase in ["phishing tips", "detect phishing", "fake website"]):
        response = ask_jarvis("Give 5 tips to detect and avoid phishing attacks! Be concise!")

    # Data Backup 💾
    elif any(phrase in command for phrase in ["backup reminder", "data backup tips", "backup data"]):
        response = ask_jarvis("Give 5 important data backup tips! Include cloud and local backup! Be concise!")

    # Software Update 🔄
    elif any(phrase in command for phrase in ["update reminder", "software update", "update tips"]):
        response = ask_jarvis("Why are software updates important? Give 3 tips for keeping software updated! Be concise!")

    # File Manager 📁
    elif any(phrase in command for phrase in ["find file", "search file", "locate file"]):
        filename = command.replace("find file", "").replace("search file", "").replace("locate file", "").strip()
        response = find_file(filename)
    elif any(phrase in command for phrase in ["create folder", "make folder", "new folder"]):
        folder = command.replace("create folder", "").replace("make folder", "").replace("new folder", "").strip()
        if folder:
            response = create_folder(f"E:/JARVIS/{folder}")
        else:
            response = "Please specify folder name Sir!"
    elif any(phrase in command for phrase in ["list files", "show files", "files in"]):
        folder = command.replace("list files in", "").replace("show files in", "").replace("files in", "").strip()
        if folder:
            response = list_files(folder)
        else:
            response = list_files("E:/JARVIS")
    elif any(phrase in command for phrase in ["disk space", "storage space", "free space"]):
        response = get_disk_space()
    elif any(phrase in command for phrase in ["clean temp", "delete temp", "clear temp files"]):
        response = clean_temp_files()
    elif any(phrase in command for phrase in ["open file", "launch file"]):
        file_path = command.replace("open file", "").replace("launch file", "").strip()
        if file_path:
            response = open_file(file_path)
        else:
            response = "Please provide file path Sir!"

    # WiFi Control 📶
    elif any(phrase in command for phrase in ["turn on wifi", "enable wifi", "wifi on"]):
        response = wifi_on()
    elif any(phrase in command for phrase in ["turn off wifi", "disable wifi", "wifi off"]):
        response = wifi_off()
    elif any(phrase in command for phrase in ["wifi status", "is wifi on", "check wifi"]):
        response = get_wifi_status()

    # Bluetooth Control 🔵
    elif any(phrase in command for phrase in ["turn on bluetooth", "enable bluetooth", "bluetooth on"]):
        response = bluetooth_on()
    elif any(phrase in command for phrase in ["turn off bluetooth", "disable bluetooth", "bluetooth off"]):
        response = bluetooth_off()

    # Battery 🔋
    elif any(phrase in command for phrase in ["battery status", "battery level", "how much battery"]):
        response = get_battery_status()
    elif any(phrase in command for phrase in ["battery saver", "optimize battery", "save battery"]):
        response = optimize_battery()

    # Clipboard 📋
    elif any(phrase in command for phrase in ["clipboard", "what is in clipboard", "show clipboard"]):
        response = get_clipboard()
    elif "copy to clipboard" in command:
        text = command.replace("copy to clipboard", "").strip()
        response = set_clipboard(text)

    # Screen Recording 🎥
    elif any(phrase in command for phrase in ["start recording", "record screen", "screen record"]):
        response = start_screen_recording()
    elif any(phrase in command for phrase in ["stop recording", "end recording"]):
        response = stop_screen_recording()

    # Dark/Light Mode 🌙☀️
    elif any(phrase in command for phrase in ["dark mode", "enable dark mode", "turn on dark mode"]):
        response = set_dark_mode()
    elif any(phrase in command for phrase in ["light mode", "enable light mode", "turn on light mode"]):
        response = set_light_mode()
    elif any(phrase in command for phrase in ["auto mode", "automatic theme", "auto dark light"]):
        response = auto_dark_light_mode()

    # Mouse & Keyboard Control 🖱️
    elif any(phrase in command for phrase in ["scroll up", "scroll page up"]):
        response = scroll_up()
    elif any(phrase in command for phrase in ["scroll down", "scroll page down"]):
        response = scroll_down()
    elif any(phrase in command for phrase in ["copy text", "copy that"]):
        response = copy_text()
    elif any(phrase in command for phrase in ["paste text", "paste that"]):
        response = paste_text()
    elif any(phrase in command for phrase in ["select all", "select everything"]):
        response = select_all()
    elif any(phrase in command for phrase in ["undo that", "undo action"]):
        response = undo()
    elif any(phrase in command for phrase in ["redo that", "redo action"]):
        response = redo()
    elif any(phrase in command for phrase in ["lock screen", "lock computer", "lock pc"]):
        response = lock_screen()
    elif "press" in command and any(key in command for key in ["ctrl", "alt", "shift", "enter", "escape", "tab"]):
        keys = command.replace("press", "").strip().split("+")
        if len(keys) > 1:
            response = hotkey(*[k.strip() for k in keys])
        else:
            response = press_key(keys[0].strip())

    # Window Management 🪟
    elif any(phrase in command for phrase in ["switch window", "next window", "alt tab"]):
        response = switch_window()
    elif any(phrase in command for phrase in ["show all windows", "task view", "all windows"]):
        response = show_all_windows()
    elif any(phrase in command for phrase in ["snap left", "window left", "move window left"]):
        response = snap_window_left()
    elif any(phrase in command for phrase in ["snap right", "window right", "move window right"]):
        response = snap_window_right()
    elif any(phrase in command for phrase in ["show desktop", "minimize all", "go to desktop"]):
        response = show_desktop()
    elif any(phrase in command for phrase in ["new desktop", "virtual desktop", "new workspace"]):
        response = new_virtual_desktop()
    elif any(phrase in command for phrase in ["next desktop", "switch desktop right"]):
        response = switch_virtual_desktop_right()
    elif any(phrase in command for phrase in ["previous desktop", "switch desktop left"]):
        response = switch_virtual_desktop_left()

    # Camera & Vision (IRIS) 👁️ - Phase 9
    elif any(phrase in command for phrase in ["take photo", "click photo", "capture photo", "take a photo"]):
        _, msg = take_photo()
        response = msg
    elif any(phrase in command for phrase in ["scan qr", "read qr", "qr code"]):
        from backend.apis.camera_vision import scan_qr_code
        response = scan_qr_code()
    elif any(phrase in command for phrase in ["read text from image", "ocr", "text from photo", "read image text"]):
        from backend.apis.camera_vision import read_text_from_image
        response = read_text_from_image()
    elif any(phrase in command for phrase in ["scan business card", "business card"]):
        from backend.apis.camera_vision import scan_business_card
        response = scan_business_card()
    elif any(phrase in command for phrase in ["scan document", "document to pdf", "scan to pdf"]):
        from backend.apis.camera_vision import scan_document_to_pdf
        response = scan_document_to_pdf()
    elif any(phrase in command for phrase in ["detect face", "face detection", "detect faces", "how many faces"]):
        from backend.apis.camera_vision import detect_faces
        response = detect_faces()
    elif any(phrase in command for phrase in ["detect gesture", "hand gesture", "gesture control"]):
        from backend.apis.camera_vision import detect_hand_gesture
        response = detect_hand_gesture()
    elif any(phrase in command for phrase in ["generate image", "create image", "make image", "draw image"]):
        prompt = command.replace("generate image", "").replace("create image", "").replace("make image", "").replace("draw image", "").strip()
        response = generate_image(prompt or "futuristic AI assistant")
    elif any(phrase in command for phrase in ["identify objects", "what do you see", "what is in front"]):
        from backend.apis.camera_vision import identify_objects
        response = identify_objects()

    # Security (AEGIS) 🔒 - Phase 10
    elif any(phrase in command for phrase in ["start intruder", "intruder detection", "watch for intruder", "enable intruder"]):
        response = start_intruder_detection()
    elif any(phrase in command for phrase in ["stop intruder", "disable intruder", "stop watching"]):
        response = stop_intruder_detection()
    elif any(phrase in command for phrase in ["privacy mode on", "enable privacy", "private mode"]):
        response = enable_privacy_mode()
    elif any(phrase in command for phrase in ["privacy mode off", "disable privacy", "normal mode"]):
        response = disable_privacy_mode()
    elif any(phrase in command for phrase in ["save password", "add password"]):
        parts = command.replace("save password for", "").replace("add password for", "").strip().split()
        if len(parts) >= 3:
            from backend.apis.security import add_password
            response = add_password(parts[0], parts[1], parts[2])
        else:
            response = "Please say: save password for [site] [username] [password] Sir!"
    elif any(phrase in command for phrase in ["get password", "password for"]):
        from backend.apis.security import get_password
        site = command.replace("get password for", "").replace("password for", "").strip()
        response = get_password(site)
    elif any(phrase in command for phrase in ["list passwords", "show passwords", "my passwords"]):
        from backend.apis.security import list_passwords
        response = list_passwords()
    elif "delete password" in command:
        from backend.apis.security import delete_password
        site = command.replace("delete password for", "").replace("delete password", "").strip()
        response = delete_password(site)
    elif "encrypt" in command:
        from backend.apis.security import encrypt_text
        text = command.replace("encrypt", "").strip()
        response = f"Encrypted: {encrypt_text(text)}"
    elif "decrypt" in command:
        from backend.apis.security import decrypt_text
        text = command.replace("decrypt", "").strip()
        response = f"Decrypted: {decrypt_text(text)}"
    elif any(phrase in command for phrase in ["hash password", "hash this"]):
        from backend.apis.security import hash_password
        text = command.replace("hash password", "").replace("hash this", "").strip()
        response = hash_password(text)

    # Everything else goes through NLU first!
    else:
        # Understand command intent
        understood_command, intent = understand_command(command)

        # Route based on intent
        if intent == "weather":
            response = get_weather()
        elif intent == "time":
            response = get_time()
        elif intent == "news":
            response = get_news()
        elif intent == "music":
            response = play_on_youtube("trending music")
        elif intent == "joke":
            response = get_joke()
        else:
            # Auto detect mood and respond accordingly
            mood, polarity, emoji = analyze_sentiment(command)
            if polarity < -0.3:
                jarvis_response = ask_jarvis(command)
                response = f"{jarvis_response} (I notice you seem {mood} Sir {emoji})"
            else:
                response = ask_jarvis(command)

        # Auto log every command to agent logs
        from backend.apis.agents_system import log_agent_activity, get_current_agent
        current_agent = get_current_agent()
        log_agent_activity(current_agent, command, response)

    # Save to database
    save_conversation(command, response)

    return {
        "command": command,
        "response": response,
        "status": "success"
    }

@app.get("/conversations")
def get_history():
    conversations = get_conversations()
    return {"conversations": conversations}

@app.get("/weather")
def weather():
    return {"response": get_weather()}

@app.get("/news")
def news():
    return {"response": get_news()}

@app.get("/joke")
def joke():
    return {"response": get_joke()}

@app.get("/nasa")
def nasa():
    return {"response": get_astronomy_picture()}

@app.get("/crypto")
def crypto():
    return {"response": get_multiple_crypto()}

import psutil

@app.get("/system")
def get_system_stats():
    try:
        cpu = psutil.cpu_percent(interval=1)
        ram = psutil.virtual_memory().percent
        battery = psutil.sensors_battery()
        bat_percent = battery.percent if battery else 0

        return {
            "cpu": cpu,
            "ram": ram,
            "battery": bat_percent
        }
    except Exception as e:
        return {"cpu": 0, "ram": 0, "battery": 0}

@app.get("/config")
def get_config():
    return {
        "wake_phrase": os.getenv("WAKE_PHRASE", "hello jarvis"),
        "user_name": os.getenv("USER_NAME", "Boss"),
        "city": os.getenv("CITY", "Jaipur")
    }

@app.get("/open")
def open_application(name: str):
    try:
        websites = {
            "youtube": "https://youtube.com",
            "google": "https://google.com",
            "github": "https://github.com",
            "whatsapp": "https://web.whatsapp.com",
            "instagram": "https://instagram.com",
            "twitter": "https://twitter.com",
            "facebook": "https://facebook.com",
            "gmail": "https://gmail.com",
            "netflix": "https://netflix.com",
            "spotify": "https://spotify.com",
        }

        apps = {
            "notepad": "notepad.exe",
            "calculator": "calc.exe",
            "paint": "mspaint.exe",
            "explorer": "explorer.exe",
            "taskmgr": "taskmgr.exe",
        }

        name = name.lower()

        if name in websites:
            webbrowser.open(websites[name])
            return {"response": f"Opening {name} Sir!"}
        elif name in apps:
            subprocess.Popen(apps[name])
            return {"response": f"Opening {name} Sir!"}
        else:
            return {"response": f"Could not find {name} Sir!"}

    except Exception as e:
        return {"response": f"Error opening {name} Sir! {str(e)}"}