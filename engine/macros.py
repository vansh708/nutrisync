# engine/macros.py

def calculate_macros(calories, weight, goal, states):

    # Base protein calculation
    if goal == "muscle_gain":
        protein = 2.0 * weight
    elif goal == "fat_loss":
        protein = 2.2 * weight
    else:
        protein = 1.6 * weight

    # Stress protein boost
    if "Stress Recovery Mode" in states:
        protein *= 1.1

    protein_cal = protein * 4

    fats_cal = calories * 0.25
    fats = fats_cal / 9

    carbs_cal = calories - (protein_cal + fats_cal)
    carbs = carbs_cal / 4

    return round(protein,1), round(carbs,1), round(fats,1)