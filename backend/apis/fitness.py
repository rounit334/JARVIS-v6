# backend/apis/fitness.py
# STORM Agent - Fitness (Phase 15)

from backend.ai.groq_brain import ask_jarvis
import webbrowser
import requests

def create_workout_plan(goal="general fitness", days=5, level="beginner"):
    prompt = f"Create a {days}-day workout plan for {goal} at {level} level. Each day: exercise name, sets, reps. Keep it concise."
    return ask_jarvis(prompt)

def get_exercise_guide(exercise):
    prompt = f"How to do '{exercise}' correctly? Steps, muscles worked, common mistakes. Keep it brief."
    return ask_jarvis(prompt)

def get_muscle_group_workout(muscle):
    prompt = f"Give 5 best exercises for {muscle}. Format: Exercise - Sets x Reps. Brief."
    return ask_jarvis(prompt)

def calculate_calories_burned(exercise, duration, weight=70):
    prompt = f"How many calories does a {weight}kg person burn doing {exercise} for {duration} minutes? Give number only with brief explanation."
    return ask_jarvis(prompt)

def calculate_running_pace(distance, time):
    try:
        parts = time.split(":")
        total_minutes = int(parts[0]) * 60 + int(parts[1]) if len(parts) > 1 else int(parts[0])
        pace = total_minutes / float(distance)
        pace_min = int(pace)
        pace_sec = int((pace - pace_min) * 60)
        return f"Your pace is {pace_min}:{pace_sec:02d} min/km Sir! Great run!"
    except:
        prompt = f"Calculate running pace for {distance}km in {time}. Give pace per km."
        return ask_jarvis(prompt)

def get_gym_tips(goal="muscle gain"):
    prompt = f"Give 5 practical gym tips for {goal}. One tip per line. No numbering."
    return ask_jarvis(prompt)

def get_home_workout(duration=30, equipment="no equipment"):
    prompt = f"Create a {duration}-minute home workout with {equipment}. List exercises with duration/reps. Concise."
    return ask_jarvis(prompt)

def get_stretching_guide(body_part="full body"):
    prompt = f"Give a {body_part} stretching routine. 5 stretches with hold time. Brief."
    return ask_jarvis(prompt)

def get_bmi_analysis(weight, height):
    try:
        height_m = height / 100
        bmi = weight / (height_m ** 2)
        if bmi < 18.5: category = "Underweight"
        elif bmi < 25: category = "Normal weight"
        elif bmi < 30: category = "Overweight"
        else: category = "Obese"
        return f"BMI: {bmi:.1f} — {category} Sir! {'Eat more protein!' if bmi < 18.5 else 'Keep it up!' if bmi < 25 else 'Time to hit the gym Sir!'}"
    except:
        return "Please provide valid weight (kg) and height (cm) Sir!"

def get_diet_plan(goal="weight loss", diet_type="vegetarian"):
    prompt = f"Create a simple 1-day {diet_type} diet plan for {goal}. Breakfast, lunch, dinner, snacks. Calories per meal. Brief."
    return ask_jarvis(prompt)

def get_protein_intake(weight, goal="muscle gain"):
    try:
        if goal == "muscle gain":
            protein = weight * 2.0
        elif goal == "weight loss":
            protein = weight * 1.6
        else:
            protein = weight * 1.2
        return f"Recommended protein intake for {goal}: {protein:.0f}g per day Sir! ({weight}kg × {2.0 if goal == 'muscle gain' else 1.6 if goal == 'weight loss' else 1.2})"
    except:
        return "Please provide valid weight Sir!"

def find_gym(city="Jaipur"):
    try:
        query = requests.utils.quote(f"gym fitness center near me {city}")
        webbrowser.open(f"https://www.google.com/maps/search/{query}")
        return f"Opening gyms near {city} Sir!"
    except Exception as e:
        return f"Error: {e}"

def get_yoga_poses(level="beginner"):
    prompt = f"List 5 {level} yoga poses with brief instructions and benefits. Concise."
    return ask_jarvis(prompt)

def handle_fitness_command(command):
    cmd = command.lower()

    if any(p in cmd for p in ["workout plan", "create workout", "make workout", "workout schedule"]):
        goal = "general fitness"
        level = "beginner"
        if "weight loss" in cmd: goal = "weight loss"
        elif "muscle" in cmd: goal = "muscle gain"
        elif "cardio" in cmd: goal = "cardio"
        if "intermediate" in cmd: level = "intermediate"
        elif "advanced" in cmd: level = "advanced"
        return create_workout_plan(goal=goal, level=level)

    elif any(p in cmd for p in ["how to do", "exercise guide", "how to perform"]):
        exercise = cmd.replace("how to do","").replace("exercise guide for","").replace("how to perform","").strip()
        return get_exercise_guide(exercise or "push ups")

    elif any(p in cmd for p in ["workout for chest", "workout for back", "workout for legs",
                                  "workout for arms", "workout for shoulders", "workout for abs",
                                  "chest exercises", "back exercises", "leg exercises"]):
        muscle = cmd.replace("workout for","").replace("exercises for","").replace("exercises","").strip()
        return get_muscle_group_workout(muscle or "chest")

    elif any(p in cmd for p in ["calories burned", "how many calories", "calorie burn"]):
        parts = cmd.replace("calories burned doing","").replace("how many calories for","").replace("calorie burn for","").strip().split(" for ")
        exercise = parts[0].strip()
        duration = parts[1].replace("minutes","").replace("mins","").strip() if len(parts) > 1 else "30"
        return calculate_calories_burned(exercise or "running", duration)

    elif any(p in cmd for p in ["running pace", "calculate pace", "my pace"]):
        parts = cmd.replace("running pace for","").replace("calculate pace for","").replace("my pace for","").strip().split(" in ")
        distance = parts[0].replace("km","").strip() if len(parts) > 0 else "5"
        time = parts[1].strip() if len(parts) > 1 else "30"
        return calculate_running_pace(distance, time)

    elif any(p in cmd for p in ["gym tips", "fitness tips", "workout tips"]):
        goal = cmd.replace("gym tips for","").replace("fitness tips for","").replace("workout tips for","").replace("gym tips","").replace("fitness tips","").replace("workout tips","").strip()
        return get_gym_tips(goal or "muscle gain")

    elif any(p in cmd for p in ["home workout", "workout at home", "no gym workout"]):
        duration = "30"
        for word in cmd.split():
            if word.isdigit():
                duration = word
                break
        return get_home_workout(duration=int(duration))

    elif any(p in cmd for p in ["stretching", "stretch routine", "stretching guide"]):
        body_part = cmd.replace("stretching for","").replace("stretch routine for","").replace("stretching guide for","").replace("stretching","").replace("stretch routine","").strip()
        return get_stretching_guide(body_part or "full body")

    elif any(p in cmd for p in ["calculate bmi", "my bmi", "bmi calculator"]):
        parts = cmd.replace("calculate bmi","").replace("my bmi","").replace("bmi calculator","").strip().split()
        nums = [s for s in parts if s.replace(".","").isdigit()]
        if len(nums) >= 2:
            return get_bmi_analysis(float(nums[0]), float(nums[1]))
        return "Please say: calculate bmi [weight in kg] [height in cm] Sir!"

    elif any(p in cmd for p in ["diet plan", "meal plan", "diet for"]):
        goal = "weight loss" if "weight loss" in cmd else "muscle gain" if "muscle" in cmd else "general health"
        diet = "vegetarian" if "veg" in cmd else "non vegetarian" if "non veg" in cmd else "vegetarian"
        return get_diet_plan(goal, diet)

    elif any(p in cmd for p in ["protein intake", "how much protein", "daily protein"]):
        parts = cmd.replace("protein intake for","").replace("how much protein for","").replace("daily protein for","").strip().split()
        nums = [s for s in parts if s.replace(".","").isdigit()]
        weight = float(nums[0]) if nums else 70
        goal = "muscle gain" if "muscle" in cmd else "weight loss" if "weight loss" in cmd else "general"
        return get_protein_intake(weight, goal)

    elif any(p in cmd for p in ["find gym", "gym near", "nearby gym"]):
        city = cmd.replace("find gym","").replace("gym near me","").replace("nearby gym","").strip()
        return find_gym(city or "Jaipur")

    elif any(p in cmd for p in ["yoga poses", "yoga routine", "yoga for"]):
        level = "beginner" if "beginner" in cmd else "advanced" if "advanced" in cmd else "beginner"
        return get_yoga_poses(level)

    return None