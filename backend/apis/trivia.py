import requests
import os
import sys
import html
sys.path.append("E:/JARVIS")
from backend.ai.groq_brain import ask_jarvis

# Score tracking
quiz_score = {"correct": 0, "total": 0}
current_question = {}

CATEGORIES = {
    "general": 9,
    "science": 17,
    "history": 23,
    "sports": 21,
    "geography": 22,
    "movies": 11,
    "music": 12,
    "computers": 18,
}

def get_trivia_question(category="general", difficulty="medium"):
    try:
        category_id = CATEGORIES.get(category.lower(), 9)
        url = f"https://opentdb.com/api.php?amount=1&category={category_id}&difficulty={difficulty}&type=multiple"
        response = requests.get(url)
        data = response.json()

        if data["response_code"] != 0:
            return None

        question_data = data["results"][0]
        question = html.unescape(question_data["question"])
        correct = html.unescape(question_data["correct_answer"])
        incorrect = [html.unescape(a) for a in question_data["incorrect_answers"]]

        # Store current question
        current_question["question"] = question
        current_question["correct"] = correct
        current_question["incorrect"] = incorrect

        # Format options
        options = incorrect + [correct]
        import random
        random.shuffle(options)
        current_question["options"] = options

        result = f"Question Sir! {question} "
        for i, option in enumerate(options):
            result += f"Option {i+1}: {option}. "

        return result

    except Exception as e:
        return f"Trivia error Sir! {str(e)}"

def check_answer(user_answer):
    try:
        if not current_question:
            return "No active question Sir! Say 'trivia question' to start!"

        correct = current_question.get("correct", "")
        quiz_score["total"] += 1

        # Check if answer matches
        user_answer_lower = user_answer.lower()
        correct_lower = correct.lower()

        if correct_lower in user_answer_lower or user_answer_lower in correct_lower:
            quiz_score["correct"] += 1
            return f"Correct Sir! 🎉 The answer is {correct}! Score: {quiz_score['correct']}/{quiz_score['total']}"
        else:
            return f"Wrong Sir! 😅 The correct answer was {correct}! Score: {quiz_score['correct']}/{quiz_score['total']}"

    except Exception as e:
        return f"Answer check error Sir! {str(e)}"

def get_quiz_score():
    try:
        if quiz_score["total"] == 0:
            return "No questions answered yet Sir!"
        accuracy = round((quiz_score["correct"] / quiz_score["total"]) * 100)
        return f"Your quiz score Sir! {quiz_score['correct']} correct out of {quiz_score['total']}! Accuracy: {accuracy}%"
    except Exception as e:
        return f"Score error Sir! {str(e)}"

def reset_quiz():
    quiz_score["correct"] = 0
    quiz_score["total"] = 0
    current_question.clear()
    return "Quiz reset Sir! Ready for a new game!"

def get_bollywood_question():
    try:
        prompt = "Ask me a medium difficulty Bollywood trivia question with 4 options. Format: Question? Option 1: X Option 2: Y Option 3: Z Option 4: W"
        question = ask_jarvis(prompt)
        return question
    except Exception as e:
        return f"Bollywood trivia error Sir! {str(e)}"

def get_cricket_question():
    try:
        prompt = "Ask me a medium difficulty Cricket trivia question with 4 options. Format: Question? Option 1: X Option 2: Y Option 3: Z Option 4: W"
        question = ask_jarvis(prompt)
        return question
    except Exception as e:
        return f"Cricket trivia error Sir! {str(e)}"

# Test
if __name__ == "__main__":
    print("Testing Trivia...")
    print(get_trivia_question("general"))