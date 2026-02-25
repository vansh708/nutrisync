# scoring.py

def health_score(bmi, heart_rate, spo2, sleep_hours):

    score = 100

    # BMI check
    if bmi < 18.5 or bmi > 25:
        score -= 15

    # Heart rate normal 60–100
    if heart_rate < 60 or heart_rate > 100:
        score -= 15

    # spo2 normal 95–100
    if spo2 < 95:
        score -= 20

    # Sleep ideal 7–8 hrs
    if sleep_hours < 7:
        score -= 15

    return max(score, 0)