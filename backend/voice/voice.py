import speech_recognition as sr
import pyttsx3
import os
from dotenv import load_dotenv

load_dotenv("config/.env")

WAKE_PHRASE = os.getenv("WAKE_PHRASE", "daddy's home")
VOICE_SPEED = int(os.getenv("VOICE_SPEED", 150))
VOICE_VOLUME = float(os.getenv("VOICE_VOLUME", 1.0))
USER_NAME = os.getenv("USER_NAME", "Boss")

def speak(text):
    print(f"JARVIS: {text}")
    try:
        engine = pyttsx3.init()
        engine.setProperty('rate', VOICE_SPEED)
        engine.setProperty('volume', VOICE_VOLUME)
        voices = engine.getProperty('voices')
        engine.setProperty('voice', voices[0].id)
        engine.say(text)
        engine.runAndWait()
        engine.stop()
        del engine
    except Exception as e:
        print(f"Voice error: {str(e)}")

def listen():
    r = sr.Recognizer()
    r.energy_threshold = 2500
    r.dynamic_energy_threshold = True
    r.pause_threshold = 0.5
    with sr.Microphone() as source:
        print("Listening...")
        r.adjust_for_ambient_noise(source, duration=1)
        try:
            audio = r.listen(source, timeout=5, phrase_time_limit=10)
            # Try Google first
            try:
                command = r.recognize_google(audio)
                print(f"You said: {command}")

                # ── Voice Auth Check ──────────────────────
                try:
                    from backend.apis.voice_recognition import load_voice_config, verify_voice
                    config = load_voice_config()
                    if config.get("auth_enabled") and config.get("enrolled"):
                        import tempfile, wave
                        tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".wav")
                        tmp_path = tmp.name
                        tmp.close()
                        with wave.open(tmp_path, 'wb') as wf:
                            wf.setnchannels(1)
                            wf.setsampwidth(2)
                            wf.setframerate(16000)
                            wf.writeframes(audio.get_wav_data())
                        is_owner, similarity = verify_voice(tmp_path)
                        import os
                        os.unlink(tmp_path)
                        if not is_owner:
                            print(f"Unknown voice! Similarity: {similarity:.3f}")
                            speak("I don't recognize your voice Sir! Access denied.")
                            return ""
                except Exception as ve:
                    print(f"Voice auth error: {ve}")
                # ─────────────────────────────────────────

                return command.lower()

            except sr.UnknownValueError:
                # Fallback to Whisper AI!
                print("Google failed! Trying Whisper AI...")
                from backend.voice.whisper_voice import listen_whisper
                command = listen_whisper(duration=5)
                if command:
                    print(f"Whisper heard: {command}")
                    return command.lower()
                return ""
        except sr.WaitTimeoutError:
            return ""
        except sr.RequestError:
            speak("Speech service is offline Sir!")
            return ""

def wait_for_wake_phrase():
    speak("JARVIS is standing by...")
    print(f"Waiting for wake phrase: '{WAKE_PHRASE}'")
    while True:
        command = listen()
        if command and ("daddy" in command or
                       "home" in command or
                       "hello" in command or
                       "jarvis" in command):
            speak(f"Welcome back {USER_NAME}! JARVIS online and ready!")
            return True

# Test
if __name__ == "__main__":
    print("Testing Voice System...")
    speak("Hello Sir! JARVIS voice system is online!")
    print("Voice test complete!")