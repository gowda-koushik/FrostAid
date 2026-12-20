import json

def lambda_handler(event, context):
    if isinstance(event.get("body"), str):
        event = json.loads(event["body"])
    elif isinstance(event.get("body"), dict):
        event = event["body"]

    elderly = int(event.get("elderly_count", 0))
    children = int(event.get("children_under_5", 0))
    shelter = event.get("shelter_condition", "adequate")
    protection = event.get("winter_protection", "sufficient")
    temperature = event.get("temperature")

    score = 0
    reasons = []

    if elderly > 0:
        score += 15
        reasons.append("Elderly person present (+15)")
    if children > 0:
        score += 15
        reasons.append("Children under 5 present (+15)")

    shelter_scores = {"none": 25, "poor": 20, "temporary": 12, "adequate": 0}
    protection_scores = {"none": 25, "limited": 15, "sufficient": 0}

    if shelter not in shelter_scores or protection not in protection_scores:
        return {"statusCode": 400, "body": json.dumps({"error": "Invalid input"})}

    score += shelter_scores[shelter]
    score += protection_scores[protection]

    if temperature is not None:
        temperature = float(temperature)
        weather_score = 20 if temperature < 0 else 15 if temperature < 5 else 10 if temperature < 10 else 5 if temperature < 15 else 0
        score += weather_score
        if weather_score:
            reasons.append(f"Cold temperature ({temperature}°C) (+{weather_score})")

    priority = "Critical" if score >= 75 else "High" if score >= 50 else "Medium" if score >= 25 else "Low"

    return {
        "statusCode": 200,
        "body": json.dumps({
            "system": "FrostAid AWS Lambda",
            "priority_score": score,
            "maximum_score": 100,
            "priority": priority,
            "reasons": reasons,
            "weather_temperature": temperature,
            "weather_available": temperature is not None
        })
    }
