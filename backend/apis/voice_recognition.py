# backend/apis/voice_recognition.py
# Voice Recognition - Phase 24 (librosa based)

import os
import json
import numpy as np
import pyaudio
import wave
import tempfile
import datetime
import librosa
from dotenv import load_dotenv

load_dotenv("config/.env")

VOICE_PROFILE_FILE = "config/voice_profile.npy"
VOICE_CONFIG_FILE  = "config/voice_config.json"

# ── Load/Save Voice Config ───────────────────────────────────
def load_voice_config():
    # Loads voice authentication config
    try:
        if os.path.exists(VOICE_CONFIG_FILE):
            with open(VOICE_CONFIG_FILE, "r") as f:
                return json.load(f)
        return {
            "enrolled": False,
            "guest_mode": False,
            "guest_until": None,
            "threshold": 0.82,
            "auth_enabled": False
        }
    except:
        return {"enrolled": False, "guest_mode": False, "guest_until": None, "threshold": 0.82, "auth_enabled": False}

def save_voice_config(config):
    # Saves voice authentication config
    os.makedirs("config", exist_ok=True)
    with open(VOICE_CONFIG_FILE, "w") as f:
        json.dump(config, f, indent=2)

# ── Record Audio ─────────────────────────────────────────────
def record_audio_sample(duration=5, samplerate=16000):
    # Records audio sample for enrollment or verification
    try:
        CHUNK = 1024
        FORMAT = pyaudio.paInt16
        CHANNELS = 1

        p = pyaudio.PyAudio()
        stream = p.open(
            format=FORMAT,
            channels=CHANNELS,
            rate=samplerate,
            input=True,
            frames_per_buffer=CHUNK
        )

        print(f"Recording for {duration} seconds...")
        frames = []
        for _ in range(0, int(samplerate / CHUNK * duration)):
            data = stream.read(CHUNK)
            frames.append(data)

        stream.stop_stream()
        stream.close()
        p.terminate()

        tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".wav")
        tmp_path = tmp.name
        tmp.close()

        wf = wave.open(tmp_path, 'wb')
        wf.setnchannels(CHANNELS)
        wf.setsampwidth(p.get_sample_size(FORMAT))
        wf.setframerate(samplerate)
        wf.writeframes(b''.join(frames))
        wf.close()

        return tmp_path
    except Exception as e:
        print(f"Recording error: {e}")
        return None

# ── Extract Voice Features using librosa ─────────────────────
def extract_voice_features(audio_path):
    # Extracts MFCC voice fingerprint using librosa
    try:
        y, sr = librosa.load(audio_path, sr=16000)
        # Extract MFCC features — voice fingerprint
        mfcc = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=40)
        # Extract additional features for better accuracy
        chroma = librosa.feature.chroma_stft(y=y, sr=sr)
        spectral_contrast = librosa.feature.spectral_contrast(y=y, sr=sr)
        # Combine all features
        features = np.concatenate([
            np.mean(mfcc, axis=1),
            np.std(mfcc, axis=1),
            np.mean(chroma, axis=1),
            np.mean(spectral_contrast, axis=1)
        ])
        return features
    except Exception as e:
        print(f"Feature extraction error: {e}")
        return None

# ── Enroll Voice ─────────────────────────────────────────────
def enroll_voice():
    # Records 3 samples and saves averaged voiceprint
    try:
        from backend.voice.voice import speak
        speak("Voice enrollment starting Sir! I will record 3 samples of your voice. Please speak naturally for 5 seconds each time.")

        features_list = []
        for i in range(3):
            speak(f"Sample {i+1} of 3. Please speak now Sir!")
            audio_path = record_audio_sample(duration=5)
            if audio_path:
                features = extract_voice_features(audio_path)
                if features is not None:
                    features_list.append(features)
                    speak(f"Sample {i+1} recorded Sir!")
                os.unlink(audio_path)

        if len(features_list) >= 2:
            # Average all samples for robust voiceprint
            avg_features = np.mean(features_list, axis=0)
            np.save(VOICE_PROFILE_FILE, avg_features)

            config = load_voice_config()
            config["enrolled"] = True
            config["auth_enabled"] = True
            config["enrolled_at"] = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            save_voice_config(config)

            speak("Voice enrollment complete Sir! JARVIS will now only respond to your voice.")
            return "Voice enrollment successful Sir!"
        else:
            speak("Enrollment failed Sir! Please try again.")
            return "Voice enrollment failed Sir!"
    except Exception as e:
        return f"Enrollment error: {e}"

# ── Verify Voice ─────────────────────────────────────────────
def verify_voice(audio_path):
    # Compares voice against saved voiceprint using cosine similarity
    try:
        config = load_voice_config()

        # Auth disabled or not enrolled → allow all
        if not config.get("enrolled") or not config.get("auth_enabled"):
            return True, 1.0

        # Guest mode active → allow all
        if config.get("guest_mode"):
            guest_until = config.get("guest_until")
            if guest_until:
                expiry = datetime.datetime.strptime(guest_until, "%Y-%m-%d %H:%M:%S")
                if datetime.datetime.now() < expiry:
                    return True, 1.0
                else:
                    config["guest_mode"] = False
                    config["guest_until"] = None
                    save_voice_config(config)

        if not os.path.exists(VOICE_PROFILE_FILE):
            return True, 1.0

        # Load saved voiceprint
        saved_features = np.load(VOICE_PROFILE_FILE)

        # Extract features from current audio
        current_features = extract_voice_features(audio_path)
        if current_features is None:
            return True, 1.0

        # Cosine similarity
        similarity = np.dot(saved_features, current_features) / (
            np.linalg.norm(saved_features) * np.linalg.norm(current_features)
        )

        threshold = config.get("threshold", 0.82)
        is_owner = similarity >= threshold

        print(f"Voice similarity: {similarity:.3f} (threshold: {threshold})")
        return is_owner, float(similarity)

    except Exception as e:
        print(f"Verification error: {e}")
        return True, 1.0

# ── Guest Mode ───────────────────────────────────────────────
def enable_guest_mode(duration_minutes=30):
    # Enables guest mode for given duration in minutes
    try:
        config = load_voice_config()
        expiry = datetime.datetime.now() + datetime.timedelta(minutes=duration_minutes)
        config["guest_mode"] = True
        config["guest_until"] = expiry.strftime("%Y-%m-%d %H:%M:%S")
        save_voice_config(config)
        from backend.voice.voice import speak
        speak(f"Guest mode enabled for {duration_minutes} minutes Sir!")
        return f"Guest mode enabled for {duration_minutes} minutes Sir!"
    except Exception as e:
        return f"Error: {e}"

def disable_guest_mode():
    # Disables guest mode immediately
    try:
        config = load_voice_config()
        config["guest_mode"] = False
        config["guest_until"] = None
        save_voice_config(config)
        from backend.voice.voice import speak
        speak("Guest mode disabled Sir! Only your voice will be accepted.")
        return "Guest mode disabled Sir!"
    except Exception as e:
        return f"Error: {e}"

# ── Enable/Disable Auth ──────────────────────────────────────
def enable_voice_auth():
    # Enables voice authentication
    config = load_voice_config()
    if not config.get("enrolled"):
        return "Please enroll your voice first Sir! Say 'enroll my voice'."
    config["auth_enabled"] = True
    save_voice_config(config)
    return "Voice authentication enabled Sir!"

def disable_voice_auth():
    # Disables voice authentication completely
    config = load_voice_config()
    config["auth_enabled"] = False
    save_voice_config(config)
    return "Voice authentication disabled Sir!"

def get_voice_status():
    # Returns current voice authentication status
    config = load_voice_config()
    enrolled = config.get("enrolled", False)
    auth_enabled = config.get("auth_enabled", False)
    guest_mode = config.get("guest_mode", False)
    guest_until = config.get("guest_until", "N/A")
    return f"""Voice Auth Status Sir:
Enrolled: {'✅ YES' if enrolled else '❌ NO'}
Auth Enabled: {'✅ YES' if auth_enabled else '❌ NO'}
Guest Mode: {'✅ ACTIVE until '+str(guest_until) if guest_mode else '❌ OFF'}"""

# ── Command Handler ──────────────────────────────────────────
def handle_voice_auth_command(command):
    cmd = command.lower()

    if any(p in cmd for p in ["enroll my voice", "register my voice", "setup voice auth"]):
        return enroll_voice()
    elif any(p in cmd for p in ["allow guest", "guest mode on", "enable guest", "jarvis allow guest"]):
        duration = next((int(w) for w in cmd.split() if w.isdigit()), 30)
        return enable_guest_mode(duration)
    elif any(p in cmd for p in ["disable guest", "guest mode off", "remove guest"]):
        return disable_guest_mode()
    elif any(p in cmd for p in ["enable voice auth", "turn on voice auth", "secure jarvis"]):
        return enable_voice_auth()
    elif any(p in cmd for p in ["disable voice auth", "turn off voice auth"]):
        return disable_voice_auth()
    elif any(p in cmd for p in ["voice status", "voice auth status", "who can use jarvis"]):
        return get_voice_status()

    return None