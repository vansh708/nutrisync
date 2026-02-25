# engine/normalizer.py

def sleep_score_from_hours(hours):
    if hours >= 7:
        return 85
    elif 5 <= hours < 7:
        return 60
    else:
        return 40