# engine/validator.py

from models.schemas import REQUIRED_FIELDS

def validate_input(data):

    # Check required fields
    for field in REQUIRED_FIELDS:
        if field not in data:
            raise ValueError(f"Missing field: {field}")

    # Logical validation
    if not (10 <= data["age"] <= 80):
        raise ValueError("Invalid age")

    if not (30 <= data["weight"] <= 200):
        raise ValueError("Invalid weight")

    if not (120 <= data["height"] <= 220):
        raise ValueError("Invalid height")

    if not (40 <= data["heart_rate"] <= 200):
        raise ValueError("Invalid heart rate")

    if not (80 <= data["spo2"] <= 100):
        raise ValueError("Invalid SpO2")

    if not (0 <= data["sleep_hours"] <= 12):
        raise ValueError("Invalid sleep hours")

    return True