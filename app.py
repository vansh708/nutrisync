# app.py

from flask import Flask, request, jsonify
from engine.decision_engine import generate_plan
from gemini import generate_meal_plan

from flask_cors import CORS


app = Flask(__name__)

# Health calculator imports
from healthLogic import *
from scoring import *

# AI meal planner imports
from engine.decision_engine import generate_plan as generate_nutrition
from gemini import generate_meal_plan

app = Flask(__name__)
CORS(app)

# ------------------------------------
# 🔥 ROUTE 1 → Health Statistics
# ------------------------------------
@app.route('/generate-stat', methods=['POST'])
def generate_stat():

    try:
        data = request.json

        age = data['age']
        weight = data['weight']
        height = data['height']
        goal = data['goal']
        heart_rate = data['heart_rate']
        spo2 = data['spo2']
        sleep_hours = data['sleep_hours']
        activity_level = data['activity_level']

        bmi = calculate_bmi(weight, height)
        bmr = calculate_bmr(weight, height, age)
        calories = adjust_for_activity(bmr, activity_level)
        final_calories = adjust_for_goal(calories, goal)

        score = health_score(bmi, heart_rate, spo2, sleep_hours)

        response = {
            "status": "success",
            "data": {
                "bmi": bmi,
                "bmr": round(bmr, 2),
                "recommended_calories": round(final_calories, 2),
                "health_score": score
            }
        }

        return jsonify(response)

    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 400



# ------------------------------------
# 🔥 ROUTE 2 → AI Meal Plan Generator
# ------------------------------------

@app.route("/generate-plan", methods=["POST"])
def generate():
    try:
        data = request.json

        # 🔹 First JSON (Nutrition) - internal use only
        nutrition_data = generate_plan(data)

        # 🔹 Second JSON (Meals) - final response
        meal_data = generate_meal_plan(nutrition_data)

        return jsonify({
            "status": "success",
            "data": meal_data   # ✅ ONLY second JSON
        })

    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 400

# ------------------------------------
if __name__ == "__main__":
    app.run(debug=True)