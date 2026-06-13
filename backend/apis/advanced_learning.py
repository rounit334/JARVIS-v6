# backend/apis/advanced_learning.py
# ATHENA Agent - Advanced Learning (Phase 18)

import random
import json
import os
import datetime
from backend.ai.groq_brain import ask_jarvis
import webbrowser
import requests

FLASHCARDS_FILE = "config/flashcards.json"
PROGRESS_FILE = "config/learning_progress.json"

# ── Flashcard System ─────────────────────────────────────────
def load_flashcards():
    try:
        if os.path.exists(FLASHCARDS_FILE):
            with open(FLASHCARDS_FILE, "r") as f:
                return json.load(f)
        return {}
    except:
        return {}

def save_flashcards(data):
    os.makedirs("config", exist_ok=True)
    with open(FLASHCARDS_FILE, "w") as f:
        json.dump(data, f, indent=2)

def create_flashcard(topic, question, answer):
    try:
        cards = load_flashcards()
        if topic not in cards:
            cards[topic] = []
        cards[topic].append({"question": question, "answer": answer, "reviewed": 0})
        save_flashcards(cards)
        return f"Flashcard created for {topic} Sir!"
    except Exception as e:
        return f"Error: {e}"

def review_flashcard(topic):
    try:
        cards = load_flashcards()
        if topic not in cards or not cards[topic]:
            return f"No flashcards found for {topic} Sir!"
        card = random.choice(cards[topic])
        return f"Question: {card['question']}\n\nAnswer: {card['answer']}"
    except Exception as e:
        return f"Error: {e}"

def generate_flashcards_ai(topic, count=5):
    prompt = f"Create {count} flashcard Q&A pairs for '{topic}'. Format each as: Q: question | A: answer. One per line."
    result = ask_jarvis(prompt)
    try:
        cards = load_flashcards()
        if topic not in cards:
            cards[topic] = []
        for line in result.split("\n"):
            if "Q:" in line and "A:" in line:
                parts = line.split("|")
                if len(parts) == 2:
                    q = parts[0].replace("Q:","").strip()
                    a = parts[1].replace("A:","").strip()
                    cards[topic].append({"question": q, "answer": a, "reviewed": 0})
        save_flashcards(cards)
        return f"Generated {count} flashcards for {topic} Sir!\n{result}"
    except:
        return result

# ── Quiz Generator ───────────────────────────────────────────
def generate_quiz(topic, count=5, difficulty="medium"):
    prompt = f"Create a {count}-question {difficulty} multiple choice quiz on '{topic}'. Format: Q: question\na) b) c) d) options\nAnswer: correct option. Separate each question with ---"
    return ask_jarvis(prompt)

# ── Spaced Repetition ────────────────────────────────────────
def get_spaced_repetition_card():
    try:
        cards = load_flashcards()
        if not cards:
            return "No flashcards found Sir! Create some first."
        all_cards = []
        for topic, topic_cards in cards.items():
            for card in topic_cards:
                all_cards.append({**card, "topic": topic})
        if not all_cards:
            return "No flashcards available Sir!"
        least_reviewed = sorted(all_cards, key=lambda x: x.get("reviewed", 0))[:5]
        card = random.choice(least_reviewed)
        return f"[{card['topic']}] {card['question']}\n\nAnswer: {card['answer']}"
    except Exception as e:
        return f"Error: {e}"

# ── Language Learning ────────────────────────────────────────
def learn_language(language, topic="greetings"):
    prompt = f"Teach me 5 common {language} phrases for '{topic}'. Format: English → {language} (pronunciation). Brief."
    return ask_jarvis(prompt)

def translate_and_learn(text, target_language):
    prompt = f"Translate '{text}' to {target_language} and explain the grammar briefly. Format: Translation: ... Grammar tip: ..."
    return ask_jarvis(prompt)

# ── Typing Speed Test ────────────────────────────────────────
def get_typing_test():
    prompt = "Give me a short typing practice sentence of exactly 10 words. Just the sentence, nothing else."
    sentence = ask_jarvis(prompt)
    return f"Type this Sir:\n'{sentence}'\n\nTime yourself and see how fast you type!"

# ── Math Practice ────────────────────────────────────────────
def generate_math_problems(level="medium", topic="algebra", count=5):
    prompt = f"Generate {count} {level} {topic} math problems with answers. Format: Problem: ... Answer: ... Separate with ---"
    return ask_jarvis(prompt)

# ── Code Challenge ───────────────────────────────────────────
def generate_code_challenge(language="python", difficulty="easy"):
    prompt = f"Give one {difficulty} {language} coding challenge with expected output. Format: Challenge: ... Example Input: ... Expected Output: ... Hint: ..."
    return ask_jarvis(prompt)

# ── Interview Questions ──────────────────────────────────────
def generate_interview_questions(role="software developer", count=5):
    prompt = f"Generate {count} common interview questions for {role}. Include brief ideal answers. Format: Q: ... A: ... Separate with ---"
    return ask_jarvis(prompt)

# ── Learning Roadmap ─────────────────────────────────────────
def get_learning_roadmap(skill):
    prompt = f"Create a step-by-step learning roadmap for '{skill}'. 6-8 steps with resources. Keep it practical."
    return ask_jarvis(prompt)

# ── Study Timer ──────────────────────────────────────────────
def start_study_session(duration=25, technique="pomodoro"):
    prompt = f"Give me a {technique} study session plan for {duration} minutes. Include breaks and focus tips."
    return ask_jarvis(prompt)

# ── Command Handler ──────────────────────────────────────────
def handle_learning_command(command):
    cmd = command.lower()

    if any(p in cmd for p in ["create flashcard", "add flashcard", "make flashcard"]):
        parts = cmd.replace("create flashcard for","").replace("add flashcard for","").replace("make flashcard for","").strip().split(":")
        topic = parts[0].strip() if len(parts) > 0 else "general"
        qa = parts[1].strip().split("?") if len(parts) > 1 else ["question", "answer"]
        question = (qa[0] + "?").strip() if len(qa) > 0 else "question"
        answer = qa[1].strip() if len(qa) > 1 else "answer"
        return create_flashcard(topic, question, answer)

    elif any(p in cmd for p in ["review flashcard", "study flashcard", "show flashcard"]):
        topic = cmd.replace("review flashcard for","").replace("study flashcard for","").replace("show flashcard for","").replace("review flashcard","").replace("study flashcard","").strip()
        return review_flashcard(topic or "general")

    elif any(p in cmd for p in ["generate flashcards", "make flashcards for", "create flashcards"]):
        topic = cmd.replace("generate flashcards for","").replace("make flashcards for","").replace("create flashcards for","").replace("generate flashcards","").strip()
        return generate_flashcards_ai(topic or "python")

    elif any(p in cmd for p in ["generate quiz", "quiz me on", "quiz on", "make quiz"]):
        topic = cmd.replace("generate quiz on","").replace("quiz me on","").replace("quiz on","").replace("make quiz on","").replace("generate quiz","").strip()
        difficulty = "hard" if "hard" in cmd else "easy" if "easy" in cmd else "medium"
        return generate_quiz(topic or "general knowledge", difficulty=difficulty)

    elif any(p in cmd for p in ["spaced repetition", "review due cards", "what should i study"]):
        return get_spaced_repetition_card()

    elif any(p in cmd for p in ["learn japanese", "learn spanish", "learn french", "learn german",
                                  "learn hindi", "learn korean", "learn chinese", "learn arabic",
                                  "learn language", "teach me"]):
        parts = cmd.replace("learn","").replace("teach me","").strip().split(" phrases for ")
        language = parts[0].strip()
        topic = parts[1].strip() if len(parts) > 1 else "greetings"
        return learn_language(language or "japanese", topic)

    elif any(p in cmd for p in ["typing test", "typing practice", "test my typing"]):
        return get_typing_test()

    elif any(p in cmd for p in ["math practice", "math problems", "give me math"]):
        level = "hard" if "hard" in cmd else "easy" if "easy" in cmd else "medium"
        topic = "calculus" if "calculus" in cmd else "algebra" if "algebra" in cmd else "arithmetic" if "arithmetic" in cmd else "algebra"
        return generate_math_problems(level=level, topic=topic)

    elif any(p in cmd for p in ["code challenge", "coding challenge", "programming challenge"]):
        lang = "javascript" if "javascript" in cmd else "java" if "java" in cmd else "python"
        diff = "hard" if "hard" in cmd else "medium" if "medium" in cmd else "easy"
        return generate_code_challenge(lang, diff)

    elif any(p in cmd for p in ["interview questions", "interview prep", "prepare interview"]):
        role = cmd.replace("interview questions for","").replace("interview prep for","").replace("prepare interview for","").replace("interview questions","").replace("interview prep","").strip()
        return generate_interview_questions(role or "software developer")

    elif any(p in cmd for p in ["learning roadmap", "how to learn", "roadmap for"]):
        skill = cmd.replace("learning roadmap for","").replace("how to learn","").replace("roadmap for","").strip()
        return get_learning_roadmap(skill or "python")

    elif any(p in cmd for p in ["study session", "start pomodoro", "focus session", "study timer"]):
        duration = next((int(w) for w in cmd.split() if w.isdigit()), 25)
        technique = "pomodoro" if "pomodoro" in cmd else "deep work" if "deep work" in cmd else "pomodoro"
        return start_study_session(duration, technique)

    return None