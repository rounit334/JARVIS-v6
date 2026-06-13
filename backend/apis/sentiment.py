from textblob import TextBlob
import sys
sys.path.append("E:/JARVIS")
from backend.ai.groq_brain import ask_jarvis

def analyze_sentiment(text):
    try:
        analysis = TextBlob(text)
        polarity = analysis.sentiment.polarity
        subjectivity = analysis.sentiment.subjectivity

        # Determine mood
        if polarity > 0.5:
            mood = "very happy"
            emoji = "😄"
        elif polarity > 0.1:
            mood = "happy"
            emoji = "🙂"
        elif polarity > -0.1:
            mood = "neutral"
            emoji = "😐"
        elif polarity > -0.5:
            mood = "sad"
            emoji = "😢"
        else:
            mood = "very sad"
            emoji = "😭"

        return mood, polarity, emoji

    except Exception as e:
        return "neutral", 0, "😐"

def get_mood_response(text):
    try:
        mood, polarity, emoji = analyze_sentiment(text)

        # JARVIS responds based on mood
        if mood == "very happy":
            response = ask_jarvis(f"Boss seems very happy! Respond with enthusiasm and share in his joy in JARVIS style!")
        elif mood == "happy":
            response = ask_jarvis(f"Boss seems happy! Respond warmly in JARVIS style!")
        elif mood == "neutral":
            response = ask_jarvis(f"Boss seems neutral. Respond normally in JARVIS style!")
        elif mood == "sad":
            response = ask_jarvis(f"Boss seems sad! Respond with genuine care and comfort in JARVIS style!")
        else:
            response = ask_jarvis(f"Boss seems very sad or upset! Respond with deep concern and support in JARVIS style!")

        return f"{emoji} {response}"

    except Exception as e:
        return f"Sentiment error Sir! {str(e)}"

def check_mood(text):
    try:
        mood, polarity, emoji = analyze_sentiment(text)
        return f"You seem {mood} Sir! {emoji} Your positivity score is {round(polarity * 100)}%"
    except Exception as e:
        return f"Mood check error Sir! {str(e)}"

# Test
if __name__ == "__main__":
    print("Testing Sentiment Analysis...")
    print(check_mood("I am so happy today!"))
    print(check_mood("I am feeling terrible"))
    print(check_mood("Just another normal day"))