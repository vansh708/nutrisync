from google import genai
import json
import re

client = genai.Client(api_key="AIzaSyAa6gUsfNGtk0yDFcyMdYGnhKEJa0ANPRY")


def generate_meal_plan(data):
    prompt = f"""
You are an AI sports nutritionist.

Daily Targets:
Calories: {data['calories']} kcal
Protein: {data['protein_g']} g
Carbs: {data['carbs_g']} g
Fats: {data['fats_g']} g

Body State:
{', '.join(data['body_state'])}

Nutrient Focus:
{', '.join(data['nutrient_focus'])}

Generate:
- Breakfast, Lunch, Dinner
- 4 options each
- 2 vegetarian + 2 non-vegetarian per meal
- Include calories, protein, carbs, fats
- Include short AI explanation for each meal
Return ONLY valid JSON.
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    raw_text = response.text.strip()

    # 🔥 Remove markdown if Gemini adds it
    cleaned_text = re.sub(r"```json|```", "", raw_text).strip()

    # 🔥 Convert string → dictionary
    meal_json = json.loads(cleaned_text)

    return meal_json