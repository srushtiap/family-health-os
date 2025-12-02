import random, time
def extract_nutrition_from_image_stub(image_path):
    # Simulate processing time
    time.sleep(0.5)
    # Return deterministic-ish mock data
    calories = random.choice([400, 500, 600, 700])
    protein = random.choice([15, 20, 30, 40])
    meal_type = random.choice(['breakfast','lunch','dinner','snack'])
    return {'calories': calories, 'protein': protein, 'meal_type': meal_type, 'confidence': round(random.uniform(0.6,0.95),2)}
