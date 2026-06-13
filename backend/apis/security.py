# backend/apis/security.py
# AEGIS Agent - Security (Phase 10)

import os
import json
import hashlib
import base64
import datetime
import cv2
import threading
from pathlib import Path
from cryptography.fernet import Fernet
from dotenv import load_dotenv

load_dotenv("config/.env")

SCREENSHOTS_DIR = Path("E:/JARVIS/screenshots")
SECURITY_DIR = Path("E:/JARVIS/config/security")
SECURITY_DIR.mkdir(exist_ok=True)

KEY_FILE = SECURITY_DIR / "secret.key"
PASSWORDS_FILE = SECURITY_DIR / "passwords.enc"
PRIVACY_MODE = False

# ── Encryption Key ──────────────────────────────────────────
def get_or_create_key():
    if KEY_FILE.exists():
        return KEY_FILE.read_bytes()
    key = Fernet.generate_key()
    KEY_FILE.write_bytes(key)
    return key

def get_cipher():
    return Fernet(get_or_create_key())

# ── Password Manager ─────────────────────────────────────────
def load_passwords():
    if not PASSWORDS_FILE.exists():
        return {}
    try:
        encrypted = PASSWORDS_FILE.read_bytes()
        decrypted = get_cipher().decrypt(encrypted)
        return json.loads(decrypted)
    except:
        return {}

def save_passwords(data):
    encrypted = get_cipher().encrypt(json.dumps(data).encode())
    PASSWORDS_FILE.write_bytes(encrypted)

def add_password(site, username, password):
    try:
        passwords = load_passwords()
        passwords[site.lower()] = {"username": username, "password": password}
        save_passwords(passwords)
        return f"Password saved for {site} Sir!"
    except Exception as e:
        return f"Error saving password: {e}"

def get_password(site):
    try:
        passwords = load_passwords()
        entry = passwords.get(site.lower())
        if entry:
            return f"{site} → Username: {entry['username']} | Password: {entry['password']}"
        return f"No password found for {site} Sir!"
    except Exception as e:
        return f"Error: {e}"

def list_passwords():
    try:
        passwords = load_passwords()
        if not passwords:
            return "No passwords saved Sir!"
        sites = list(passwords.keys())
        return f"Saved passwords for: {', '.join(sites)}"
    except Exception as e:
        return f"Error: {e}"

def delete_password(site):
    try:
        passwords = load_passwords()
        if site.lower() in passwords:
            del passwords[site.lower()]
            save_passwords(passwords)
            return f"Password deleted for {site} Sir!"
        return f"No password found for {site} Sir!"
    except Exception as e:
        return f"Error: {e}"

# ── Encrypted Conversations ──────────────────────────────────
def encrypt_text(text):
    try:
        encrypted = get_cipher().encrypt(text.encode())
        return base64.urlsafe_b64encode(encrypted).decode()
    except Exception as e:
        return f"Encryption error: {e}"

def decrypt_text(encrypted_text):
    try:
        decoded = base64.urlsafe_b64decode(encrypted_text.encode())
        decrypted = get_cipher().decrypt(decoded)
        return decrypted.decode()
    except Exception as e:
        return f"Decryption error: {e}"

# ── Privacy Mode ─────────────────────────────────────────────
def enable_privacy_mode():
    global PRIVACY_MODE
    PRIVACY_MODE = True
    return "Privacy mode enabled Sir! Conversations will not be saved."

def disable_privacy_mode():
    global PRIVACY_MODE
    PRIVACY_MODE = False
    return "Privacy mode disabled Sir! Back to normal."

def is_privacy_mode():
    return PRIVACY_MODE

# ── Intruder Detection ───────────────────────────────────────
intruder_active = False
intruder_thread = None

def start_intruder_detection():
    global intruder_active, intruder_thread
    intruder_active = True

    def detect():
        cap = cv2.VideoCapture(0)
        if not cap.isOpened():
            return
        face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
        ret, bg_frame = cap.read()
        bg_gray = cv2.cvtColor(bg_frame, cv2.COLOR_BGR2GRAY) if ret else None
        print("AEGIS: Intruder detection active...")

        while intruder_active:
            ret, frame = cap.read()
            if not ret:
                break
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            faces = face_cascade.detectMultiScale(gray, 1.1, 5)
            if len(faces) > 0:
                filename = SCREENSHOTS_DIR / f"intruder_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg"
                for (x, y, w, h) in faces:
                    cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 0, 255), 2)
                cv2.imwrite(str(filename), frame)
                print(f"AEGIS ALERT: Intruder detected! Saved: {filename.name}")
            import time
            time.sleep(2)
        cap.release()

    intruder_thread = threading.Thread(target=detect, daemon=True)
    intruder_thread.start()
    return "AEGIS intruder detection activated Sir! I'm watching."

def stop_intruder_detection():
    global intruder_active
    intruder_active = False
    return "Intruder detection stopped Sir!"

# ── Hash Password ────────────────────────────────────────────
def hash_password(password):
    hashed = hashlib.sha256(password.encode()).hexdigest()
    return f"SHA256 Hash: {hashed}"

# ── Command Handler ──────────────────────────────────────────
def handle_security_command(command):
    cmd = command.lower()

    if any(p in cmd for p in ["start intruder", "intruder detection", "watch for intruder", "enable intruder"]):
        return start_intruder_detection()
    elif any(p in cmd for p in ["stop intruder", "disable intruder", "stop watching"]):
        return stop_intruder_detection()
    elif any(p in cmd for p in ["privacy mode on", "enable privacy", "private mode"]):
        return enable_privacy_mode()
    elif any(p in cmd for p in ["privacy mode off", "disable privacy", "normal mode"]):
        return disable_privacy_mode()
    elif "save password" in cmd or "add password" in cmd:
        parts = cmd.replace("save password for", "").replace("add password for", "").strip().split()
        if len(parts) >= 3:
            return add_password(parts[0], parts[1], parts[2])
        return "Please say: save password for [site] [username] [password] Sir!"
    elif "get password" in cmd or "password for" in cmd:
        site = cmd.replace("get password for", "").replace("password for", "").strip()
        return get_password(site)
    elif any(p in cmd for p in ["list passwords", "show passwords", "my passwords"]):
        return list_passwords()
    elif "delete password" in cmd:
        site = cmd.replace("delete password for", "").replace("delete password", "").strip()
        return delete_password(site)
    elif "encrypt" in cmd:
        text = cmd.replace("encrypt", "").strip()
        return f"Encrypted: {encrypt_text(text)}"
    elif "decrypt" in cmd:
        text = cmd.replace("decrypt", "").strip()
        return f"Decrypted: {decrypt_text(text)}"
    elif "hash password" in cmd or "hash this" in cmd:
        text = cmd.replace("hash password", "").replace("hash this", "").strip()
        return hash_password(text)
    return None