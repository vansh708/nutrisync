# engine/energy.py

from config import ACTIVITY_MULTIPLIERS, GOAL_ADJUSTMENTS

def calculate_bmr(weight, height, age, gender):
    if gender.lower() == "male":
        return (10 * weight) + (6.25 * height) - (5 * age) + 5
    else:
        return (10 * weight) + (6.25 * height) - (5 * age) - 161


def calculate_tdee(bmr, activity_level):
    multiplier = ACTIVITY_MULTIPLIERS.get(activity_level, 1.2)
    return bmr * multiplier


def adjust_for_goal(tdee, goal):
    adjustment = GOAL_ADJUSTMENTS.get(goal, 0)
    return tdee + adjustment