

def calculate_priority(request, temperature=None):

    score = 0
    reasons = []

    # 1. Vulnerable people
    if request.elderly_count > 0:
        score += 15
        reasons.append("Elderly person present (+15)")

    if request.children_under_5 > 0:
        score += 15
        reasons.append("Children under 5 present (+15)")

    # 2. Shelter condition
    shelter_scores = {
        "none": 25,
        "poor": 20,
        "temporary": 12,
        "adequate": 0
    }

    shelter_score = shelter_scores[request.shelter_condition]
    score += shelter_score

    if shelter_score > 0:
        reasons.append(
            f"Shelter condition: {request.shelter_condition} (+{shelter_score})"
        )

    # 3. Winter protection
    protection_scores = {
        "none": 25,
        "limited": 15,
        "sufficient": 0
    }

    protection_score = protection_scores[request.winter_protection]
    score += protection_score

    if protection_score > 0:
        reasons.append(
            f"Winter protection: {request.winter_protection} (+{protection_score})"
        )

    # 4. Weather intelligence
    weather_score = 0

    if temperature is not None:

        if temperature < 0:
            weather_score = 20
        elif temperature < 5:
            weather_score = 15
        elif temperature < 10:
            weather_score = 10
        elif temperature < 15:
            weather_score = 5

        score += weather_score

        if weather_score > 0:
            reasons.append(
                f"Cold temperature ({temperature}°C) (+{weather_score})"
            )

    # 5. Priority classification
    if score >= 75:
        priority = "Critical"
    elif score >= 50:
        priority = "High"
    elif score >= 25:
        priority = "Medium"
    else:
        priority = "Low"

    return {
        "score": score,
        "maximum_score": 100,
        "priority": priority,
        "reasons": reasons,
        "weather_temperature": temperature,
        "weather_available": temperature is not None
    }
