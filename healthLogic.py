# health_logic.py

def calculate_bmi(weight, height):
    """
    Calculate BMI
    weight: in kg
    height: in cm
    """
    height_m = height / 100
    return round(weight / (height_m ** 2), 2)


def calculate_bmr(weight, height, age):
    """
    Calculate BMR using Mifflin-St Jeor Equation (Male default)
    """
    return 10 * weight + 6.25 * height - 5 * age + 5


def adjust_for_activity(bmr, activity_level):
    """
    Adjust calories based on activity level
    """
    multiplier = {
        "low": 1.2,
        "moderate": 1.55,
        "high": 1.9
    }
    return bmr * multiplier.get(activity_level, 1.2)


def adjust_for_goal(calories, goal):
    """
    Adjust calories based on fitness goal
    """
    if goal == "weight_loss":
        return calories - 300
    elif goal == "muscle_gain":
        return calories + 300
    return calories