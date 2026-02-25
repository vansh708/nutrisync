# config.py

# Heart rate difference thresholds (compared to baseline)
STRESS_HR_DIFF = 20
EXERTION_HR_DIFF = 25

# Oxygen threshold
LOW_SPO2_THRESHOLD = 95

# Sleep score threshold
LOW_SLEEP_SCORE = 50

# Activity multipliers for TDEE
ACTIVITY_MULTIPLIERS = {
    "low": 1.2,
    "moderate": 1.4,
    "high": 1.6
}

# Goal calorie adjustments
GOAL_ADJUSTMENTS = {
    "fat_loss": -400,
    "muscle_gain": 300,
    "maintenance": 0,
    "recovery": 200
}