# engine/state_detector.py

from config import STRESS_HR_DIFF, EXERTION_HR_DIFF, LOW_SPO2_THRESHOLD

def detect_states(data, sleep_score, baseline_hr=70):

    states = []
    nutrients = []
    adjustments = []

    hr_diff = data["heart_rate"] - baseline_hr

    # Stress detection
    if hr_diff > STRESS_HR_DIFF and sleep_score < 60:
        states.append("Stress Recovery Mode")
        nutrients.append("Magnesium")
        adjustments.append("Protein boosted for recovery")

    # Oxygen concern
    if data["spo2"] < LOW_SPO2_THRESHOLD:
        states.append("Oxygen Efficiency Concern")
        nutrients.append("Iron")

    # High exertion
    if hr_diff > EXERTION_HR_DIFF and data["activity_level"] == "high":
        states.append("High Exertion Mode")
        nutrients.append("Electrolytes")
        adjustments.append("Carb increase for exertion")

    return states, list(set(nutrients)), adjustments