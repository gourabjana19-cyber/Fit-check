def get_bmi_info(bmi):
    if bmi < 18.5:
        return "Underweight", "#38bdf8"
    elif bmi < 25:
        return "Normal", "#34d399"
    elif bmi < 30:
        return "Overweight", "#fbbf24"
    else:
        return "Obese", "#f87171"


def get_fitness_plan(result):
    plans = {
        "Slim": {
            "goal": "Muscle Gain",
            "diet": (
                "High-protein diet (1.6-2.2 g/kg body weight). "
                "Focus on chicken, eggs, legumes, and dairy."
            ),
            "exercise": (
                "Strength training 4x/week with progressive overload. "
                "Compound lifts: squat, deadlift, bench press."
            ),
            "tip": "Eat in a slight caloric surplus (+200-300 kcal).",
        },
        "Average": {
            "goal": "Maintain & Tone",
            "diet": (
                "Balanced macros: 40% carbs, 30% protein, 30% fat. "
                "Prioritize whole foods."
            ),
            "exercise": (
                "Mix of strength (3x/week) and cardio (2x/week). "
                "Focus on consistency."
            ),
            "tip": "Track calories for 2 weeks to find maintenance.",
        },
        "Chubby": {
            "goal": "Fat Loss",
            "diet": (
                "Caloric deficit of 300-500 kcal/day. "
                "High fibre and high protein to stay full."
            ),
            "exercise": (
                "Cardio 3-4x/week (HIIT or brisk walk) plus "
                "strength training to preserve muscle."
            ),
            "tip": (
                "Avoid liquid calories and sleep 7-9 hours to "
                "manage cortisol and hunger."
            ),
        },
    }
    for key in plans:
        if key in result:
            return plans[key]
    return {}


def calc_tdee(weight_kg, height_cm, age, gender, activity):
    if gender == "Male":
        bmr = 10 * weight_kg + 6.25 * height_cm - 5 * age + 5
    else:
        bmr = 10 * weight_kg + 6.25 * height_cm - 5 * age - 161
    multipliers = {
        "Sedentary (desk job, no exercise)": 1.2,
        "Lightly active (1-3 days/week)": 1.375,
        "Moderately active (3-5 days/week)": 1.55,
        "Very active (6-7 days/week)": 1.725,
        "Athlete (2x training/day)": 1.9,
    }
    return bmr * multipliers[activity]