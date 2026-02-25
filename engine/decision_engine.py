# engine/decision_engine.py

from engine.validator import validate_input
from engine.normalizer import sleep_score_from_hours
from engine.energy import calculate_bmr, calculate_tdee, adjust_for_goal
from engine.state_detector import detect_states
from engine.macros import calculate_macros

def generate_plan(data):

    validate_input(data)

    sleep_score = sleep_score_from_hours(data["sleep_hours"])

    bmr = calculate_bmr(data["weight"], data["height"], data["age"], data["gender"])
    tdee = calculate_tdee(bmr, data["activity_level"])
    final_calories = adjust_for_goal(tdee, data["goal"])

    states, nutrients, adjustments = detect_states(data, sleep_score)

    protein, carbs, fats = calculate_macros(final_calories, data["weight"], data["goal"], states)

    return {
        "calories": round(final_calories),
        "protein_g": protein,
        "carbs_g": carbs,
        "fats_g": fats,
        "body_state": states,
        "nutrient_focus": nutrients,
        "adjustments_applied": adjustments
    }