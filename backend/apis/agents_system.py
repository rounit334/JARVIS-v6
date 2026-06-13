# backend/apis/agents_system.py
# AI Agents System - Phase 23

import asyncio
import edge_tts
import os
import json
import datetime
import pygame
import tempfile
import threading
from dotenv import load_dotenv

load_dotenv("config/.env")

AGENT_LOG_FILE = "config/agent_logs.json"
CURRENT_AGENT_FILE = "config/current_agent.json"

# ── Agent Definitions ────────────────────────────────────────
AGENTS = {
    "JARVIS":   {"gender": "male",   "role": "Main Head",        "tagline": "JARVIS online. All systems operational Sir."},
    "HERMES":   {"gender": "male",   "role": "Research",         "tagline": "HERMES online. Research and intelligence at your service Sir."},
    "VULCAN":   {"gender": "male",   "role": "System Control",   "tagline": "VULCAN online. System control ready Sir."},
    "ATHENA":   {"gender": "male",   "role": "Learning",         "tagline": "ATHENA online. Knowledge and learning systems active Sir."},
    "NEO":      {"gender": "male",   "role": "ML",               "tagline": "NEO online. Machine learning and predictions ready Sir."},
    "ATLAS":    {"gender": "male",   "role": "Maps",             "tagline": "ATLAS online. Maps and navigation standing by Sir."},
    "STORM":    {"gender": "male",   "role": "Fitness",          "tagline": "STORM online. Fitness and health systems active Sir."},
    "JONATHAN": {"gender": "male",   "role": "Developer",        "tagline": "JONATHAN online. Developer tools ready Sir."},
    "KRONOS":   {"gender": "male",   "role": "Daily Intel",      "tagline": "KRONOS online. Daily intelligence systems operational Sir."},
    "ULTRON":   {"gender": "male",   "role": "Creative Writing", "tagline": "ULTRON online. Creative writing systems ready Sir."},
    "APOLLO":   {"gender": "male",   "role": "Entertainment",    "tagline": "APOLLO online. Entertainment systems active Sir."},
    "ZEUS":     {"gender": "male",   "role": "Smart Alerts",     "tagline": "ZEUS online. Smart alerts and monitoring ready Sir."},
    "MERCURY":  {"gender": "female", "role": "Communication",    "tagline": "MERCURY online. Communication systems active Sir."},
    "MIDAS":    {"gender": "female", "role": "Finance",          "tagline": "MIDAS online. Finance and market systems ready Sir."},
    "EVA":      {"gender": "female", "role": "Health",           "tagline": "EVA online. Health monitoring systems active Sir."},
    "BHARAT":   {"gender": "female", "role": "India",            "tagline": "BHARAT online. India specific systems ready Sir."},
    "AEGIS":    {"gender": "female", "role": "Security",         "tagline": "AEGIS online. Security protocols active Sir."},
    "HELIOS":   {"gender": "female", "role": "Influencer",       "tagline": "HELIOS online. Social media and influencer systems ready Sir."},
    "ROXY":     {"gender": "female", "role": "Music",            "tagline": "ROXY online. Advanced music systems active Sir."},
    "IRIS":     {"gender": "female", "role": "Vision",           "tagline": "IRIS online. Vision and camera systems ready Sir."},
    "NIKE":     {"gender": "female", "role": "Gaming",           "tagline": "NIKE online. Gamification systems active Sir."},
}

MALE_VOICE   = "en-US-GuyNeural"
FEMALE_VOICE = "en-US-JennyNeural"
assemble_stop = False

AGENT_VOICES = {
    "HERMES":   "en-US-GuyNeural",
    "VULCAN":   "en-US-EricNeural",
    "ATHENA":   "en-US-RogerNeural",
    "NEO":      "en-US-SteffanNeural",
    "ATLAS":    "en-US-AndrewNeural",
    "STORM":    "en-US-BrianNeural",
    "JONATHAN": "en-US-GuyNeural",
    "KRONOS":   "en-US-ChristopherNeural",
    "ULTRON":   "en-US-EricNeural",
    "APOLLO":   "en-US-RogerNeural",
    "ZEUS":     "en-US-SteffanNeural",
    "MERCURY":  "en-US-JennyNeural",
    "MIDAS":    "en-US-AriaNeural",
    "EVA":      "en-US-SaraNeural",
    "BHARAT":   "en-US-NancyNeural",
    "AEGIS":    "en-US-JennyNeural",
    "HELIOS":   "en-US-AriaNeural",
    "ROXY":     "en-US-SaraNeural",
    "IRIS":     "en-US-NancyNeural",
    "NIKE":     "en-US-JennyNeural",
}

# ── JARVIS Voice ─────────────────────────────────────────────
def speak_jarvis(text):
    # JARVIS always uses his original pyttsx3 voice
    try:
        from backend.voice.voice import speak
        speak(text)
    except Exception as e:
        print(f"JARVIS speak error: {e}")

# ── Edge TTS Helper ──────────────────────────────────────────
async def speak_with_voice(text, voice):
    # Speaks text using specified edge-tts voice
    try:
        communicate = edge_tts.Communicate(text, voice)
        with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as tmp:
            tmp_path = tmp.name
        await communicate.save(tmp_path)
        pygame.mixer.init()
        pygame.mixer.music.load(tmp_path)
        pygame.mixer.music.play()
        while pygame.mixer.music.get_busy():
            await asyncio.sleep(0.1)
        pygame.mixer.music.stop()
        pygame.mixer.quit()
        os.unlink(tmp_path)
    except Exception as e:
        print(f"TTS error: {e}")

def run_async_speech(text, voice):
    # Runs edge-tts in separate thread — avoids asyncio conflict with FastAPI
    def _speak():
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        loop.run_until_complete(speak_with_voice(text, voice))
        loop.close()
    t = threading.Thread(target=_speak, daemon=True)
    t.start()
    t.join()  # Wait for speech to finish before continuing

def speak_agent(agent_name, text):
    # JARVIS uses pyttsx3, all other agents use edge-tts via thread
    try:
        if agent_name.upper() == "JARVIS":
            speak_jarvis(text)
        else:
            voice = AGENT_VOICES.get(agent_name.upper(), MALE_VOICE)
            run_async_speech(text, voice)
    except Exception as e:
        print(f"Agent speak error: {e}")

# ── Load/Save Current Agent ──────────────────────────────────
def get_current_agent():
    # Returns currently active agent name
    try:
        if os.path.exists(CURRENT_AGENT_FILE):
            with open(CURRENT_AGENT_FILE, "r") as f:
                data = json.load(f)
                return data.get("agent", "JARVIS")
        return "JARVIS"
    except:
        return "JARVIS"

def set_current_agent(agent_name):
    # Sets the currently active agent
    try:
        os.makedirs("config", exist_ok=True)
        with open(CURRENT_AGENT_FILE, "w") as f:
            json.dump({
                "agent": agent_name.upper(),
                "activated_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }, f)
    except Exception as e:
        print(f"Agent set error: {e}")

# ── Agent Logging ────────────────────────────────────────────
def log_agent_activity(agent, command, response):
    # Silently logs all agent activity in background
    try:
        logs = {}
        if os.path.exists(AGENT_LOG_FILE):
            with open(AGENT_LOG_FILE, "r") as f:
                logs = json.load(f)
        today = datetime.datetime.now().strftime("%Y-%m-%d")
        if today not in logs:
            logs[today] = []
        logs[today].append({
            "time": datetime.datetime.now().strftime("%H:%M:%S"),
            "agent": agent,
            "command": command,
            "response": response[:100]
        })
        os.makedirs("config", exist_ok=True)
        with open(AGENT_LOG_FILE, "w") as f:
            json.dump(logs, f, indent=2)
    except Exception as e:
        print(f"Log error: {e}")

# ── Agent Activation ─────────────────────────────────────────
def activate_agent(agent_name):
    # Activates given agent and speaks activation with correct voice
    agent_name = agent_name.upper().strip()
    if agent_name not in AGENTS:
        for name in AGENTS:
            if agent_name.lower() in name.lower():
                agent_name = name
                break
        else:
            return f"Agent {agent_name} not found Sir!"

    set_current_agent(agent_name)
    agent = AGENTS[agent_name]
    msg = f"{agent_name} activated Sir!"

    speak_jarvis(f"Activating {agent_name} Sir.")

    if agent_name != "JARVIS":
        voice = AGENT_VOICES.get(agent_name, MALE_VOICE)
        run_async_speech(agent["tagline"], voice)
    else:
        speak_jarvis(agent["tagline"])

    try:
        from backend.main_api import push_agent_message
        push_agent_message(agent_name, agent["tagline"])
    except Exception as e:
        print(f"Push message error: {e}")
    return msg

def deactivate_agent():
    # Returns control to JARVIS using pyttsx3
    set_current_agent("JARVIS")
    msg = "JARVIS back in control Sir! All systems nominal."
    speak_jarvis(msg)
    try:
        from backend.main_api import push_agent_message
        push_agent_message("JARVIS", msg)
    except Exception as e:
        print(f"Push message error: {e}")
    return msg

# ── Agents Assemble ──────────────────────────────────────────
def agents_assemble():
    # All 21 agents report sequentially — runs in background thread
    global assemble_stop
    assemble_stop = False

    def _assemble():
        global assemble_stop

        speak_jarvis("Initiating Agents Assemble protocol. All agents reporting in Sir.")

        for agent_name, agent_info in AGENTS.items():
            if assemble_stop:
                speak_jarvis("Agents Assemble protocol terminated Sir.")
                break

            if agent_name == "JARVIS":
                speak_jarvis(agent_info["tagline"])
            else:
                voice = AGENT_VOICES.get(agent_name, MALE_VOICE)
                run_async_speech(agent_info["tagline"], voice)

            try:
                from backend.main_api import push_agent_message
                push_agent_message(agent_name, agent_info["tagline"])
            except Exception as e:
                print(f"Push message error: {e}")

        if not assemble_stop:
            speak_jarvis("All 21 agents assembled and ready Sir! Awaiting your orders.")

    # Run in background thread — FastAPI won't block
    thread = threading.Thread(target=_assemble, daemon=True)
    thread.start()
    return "Agents Assemble initiated Sir!"

def stop_assemble():
    # Stops agents assemble protocol immediately
    global assemble_stop
    assemble_stop = True
    speak_jarvis("Agents Assemble protocol stopped Sir!")
    return "Agents Assemble protocol stopped Sir!"

# ── Agent Status ─────────────────────────────────────────────
def get_agent_status():
    # Returns current active agent and all agents list
    current = get_current_agent()
    result = f"Active Agent: {current}\n\n"
    result += "All Agents:\n"
    for name, info in AGENTS.items():
        status = "🟢 ACTIVE" if name == current else "⚪ STANDBY"
        result += f"{status} {name} — {info['role']}\n"
    return result

def get_agent_logs(date=None):
    # Returns agent activity logs for given date
    try:
        if not os.path.exists(AGENT_LOG_FILE):
            return "No agent logs found Sir!"
        with open(AGENT_LOG_FILE, "r") as f:
            logs = json.load(f)
        date = date or datetime.datetime.now().strftime("%Y-%m-%d")
        day_logs = logs.get(date, [])
        if not day_logs:
            return f"No logs for {date} Sir!"
        result = f"Agent logs for {date}:\n"
        for log in day_logs[-10:]:
            result += f"[{log['time']}] {log['agent']}: {log['command'][:30]}\n"
        return result
    except Exception as e:
        return f"Error: {e}"

# ── Command Handler ──────────────────────────────────────────
def handle_agents_command(command):
    cmd = command.lower()

    if any(p in cmd for p in ["activate agent", "jarvis activate", "switch to agent"]):
        agent = cmd.replace("activate agent","").replace("jarvis activate","").replace("switch to agent","").replace("activate","").strip()
        return activate_agent(agent or "HERMES")
    elif any(p in cmd for p in ["jarvis take over", "deactivate agent", "back to jarvis", "jarvis come back"]):
        return deactivate_agent()
    elif any(p in cmd for p in ["agent status", "which agent", "current agent", "active agent"]):
        return get_agent_status()
    elif any(p in cmd for p in ["agent logs", "show agent logs", "what did agents do"]):
        return get_agent_logs()

    return None