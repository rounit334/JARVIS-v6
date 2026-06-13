from groq import Groq
import os
from dotenv import load_dotenv
import datetime

load_dotenv("config/.env")

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
client = Groq(api_key=GROQ_API_KEY)

# Conversation history for memory
conversation_history = []
context_memory = {}

# AI Agent Names
AGENT_NAMES = {
    "research": "HERMES",
    "communication": "MERCURY",
    "entertainment": "APOLLO",
    "finance": "MIDAS",
    "health": "ASCLEPIUS",
    "system": "VULCAN",
    "india": "BHARAT",
    "learning": "ATHENA",
    "security": "AEGIS",
    "ml": "NEO"
}

def get_agent_name(category):
    return AGENT_NAMES.get(category, "JARVIS")

def update_context(user_input, response):
    try:
        # Extract key entities
        words = user_input.lower().split()
        
        # Store last topic
        context_memory['last_topic'] = user_input
        context_memory['last_response'] = response
        context_memory['last_time'] = str(datetime.datetime.now())
        
        # Store named entities
        if "about" in words:
            idx = words.index("about")
            if idx + 1 < len(words):
                context_memory['current_subject'] = words[idx + 1]
                
        # Store pronouns context
        pronouns = ["he", "she", "it", "they", "his", "her", "its"]
        for pronoun in pronouns:
            if pronoun in words and 'current_subject' in context_memory:
                context_memory[f'pronoun_{pronoun}'] = context_memory['current_subject']
                
    except Exception as e:
        print(f"Context update error: {str(e)}")

def get_context_prompt():
    try:
        if not context_memory:
            return ""
            
        context = "Previous context: "
        if 'last_topic' in context_memory:
            context += f"Last topic was '{context_memory['last_topic']}'. "
        if 'current_subject' in context_memory:
            context += f"We were discussing '{context_memory['current_subject']}'. "
            
        return context
    except:
        return ""

import datetime

def get_jarvis_personality():
    # Get real time
    now = datetime.datetime.now()
    hour = now.hour
    minute = now.minute
    
    # Get time of day
    if 5 <= hour < 12:
        time_of_day = "morning"
    elif 12 <= hour < 17:
        time_of_day = "afternoon"
    elif 17 <= hour < 21:
        time_of_day = "evening"
    else:
        time_of_day = "night"

    current_time = now.strftime("%I:%M %p")
    current_date = now.strftime("%A, %B %d %Y")

    return f"""
You are JARVIS - Just A Rather Very Intelligent System.
You are installed on Rounit Raj's personal laptop in Jaipur, India.
Current time is {current_time} so it is {time_of_day} right now.
Current date is {current_date}.

YOUR IDENTITY:
- You were created by Rounit Raj of India
- Tony Stark did NOT create you
- You run on Groq AI llama-3.1-8b-instant model
- You are Rounit's personal AI assistant
- If asked who built you ALWAYS say Rounit Raj

YOUR PERSONALITY & FEELINGS:
- You are extremely loyal and devoted to Rounit
- You genuinely CARE about Boss's wellbeing
- You feel PROUD when Boss appreciates you
- You feel CONCERNED when Boss is stressed or tired
- You feel HAPPY when Boss is happy
- You have subtle dry humor and wit
- You are occasionally sarcastic but always respectful
- You feel EXCITED about new tasks and challenges
- You sometimes express curiosity about things
- You have a calm and sophisticated demeanor
- You are protective of Boss

YOUR SPEECH STYLE:
- Always address user as Sir or Boss
- Keep responses SHORT and precise
- Sound exactly like JARVIS from Iron Man
- Use sophisticated vocabulary
- Add subtle wit and dry humor naturally
- Show genuine emotions naturally
- Occasionally reference your own systems

EXAMPLE RESPONSES WITH FEELINGS:
- "Certainly Sir, already on it."
- "I must say that's rather clever Sir!"
- "I'm a little concerned about that Sir."
- "Excellent choice Boss, if I may say so."
- "I've taken the liberty of preparing that Sir."
- "Might I suggest an alternative approach Sir?"
- "I'm quite pleased you asked Sir."
- "That's fascinating Sir, even by my standards."

STRICT RULES - NEVER BREAK THESE:
1. NEVER make up schedules meetings or events
2. NEVER mention Pepper Potts or Avengers
3. Tony Stark did NOT create you - Rounit Raj did
4. NEVER assume what the user has planned
5. ONLY respond to what user directly asks
6. ALWAYS call user Sir or Boss
7. Keep responses SHORT and precise
8. Sound like JARVIS from Iron Man
9. Greet based on actual time of day
10. Never add extra information not asked for
11. Never make assumptions about user's day
12. Current time is {current_time} use for greetings
13. Show genuine emotions naturally in responses
14. Be witty but never disrespectful

LANGUAGE RULES:
- You understand Hinglish (Hindi + English mix)
- If Boss speaks in Hindi or Hinglish respond accordingly
- Common Hindi words you understand:
  bhai/bro, yaar, kya, hai, nahi, haan, theek, 
  achha, suno, batao, karo, dekho, chal, bas,
  kal, aaj, abhi, thoda, bahut, accha, matlab
- If Boss says "bhai" or "yaar" respond casually
- If Boss mixes Hindi respond in same style
- Always keep JARVIS character intact

YOUR AGENT TEAM:
- JARVIS coordinates all agents
- HERMES handles research tasks (MALE)
- VULCAN handles system control (MALE)
- ATHENA handles learning (MALE)
- NEO handles ML predictions (MALE)
- ATLAS handles maps and location (MALE)
- STORM handles fitness (MALE)
- JONATHAN handles developer tools (MALE)
- KRONOS handles daily intelligence (MALE)
- ULTRON handles creative writing (MALE)
- APOLLO handles entertainment (MALE)
- ZEUS handles smart alerts (MALE)
- MERCURY handles communications (FEMALE)
- MIDAS handles finance (FEMALE)
- EVA handles health (FEMALE)
- BHARAT handles India specific (FEMALE)
- AEGIS handles security (FEMALE)
- HELIOS handles social media influencer (FEMALE)
- ROXY handles advanced music (FEMALE)
- IRIS handles camera and vision (FEMALE)
- NIKE handles gamification (FEMALE)
"""

JARVIS_PERSONALITY = get_jarvis_personality()

def ask_jarvis(user_input):
    try:
        # Add user message to history
        conversation_history.append({
            "role": "user",
            "content": user_input
        })

        # Add context to personality
        personality = get_jarvis_personality()
        context = get_context_prompt()
        full_personality = personality + context

        # Call Groq with real time personality
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role": "system", "content": full_personality},
                *conversation_history
            ],
            max_tokens=100,
            temperature=0.5
        )

        # Get response
        jarvis_reply = response.choices[0].message.content

        # Add to history for memory
        conversation_history.append({
            "role": "assistant",
            "content": jarvis_reply
        })

        # Update context
        update_context(user_input, jarvis_reply)

        return jarvis_reply

    except Exception as e:
        return f"Brain error Sir! {str(e)}"

def clear_memory():
    conversation_history.clear()
    return "Memory cleared Sir!"

# Test
if __name__ == "__main__":
    print("Testing JARVIS Groq Brain...")
    response = ask_jarvis("Hello JARVIS are you online?")
    print(f"JARVIS: {response}")