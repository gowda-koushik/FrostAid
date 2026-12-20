

import random
import pandas as pd

random.seed(42)

records = []

shelter_conditions = [
    "none", "poor", "temporary", "adequate"
]

winter_protection_levels = [
    "none", "limited", "sufficient"
]


def assign_urgency(elderly, children, shelter, protection, temperature):

    score = 0

    # Vulnerable household members
    if elderly > 0:
        score += 15

    if children > 0:
        score += 15

    # Shelter condition
    shelter_scores = {
        "none": 25,
        "poor": 20,
        "temporary": 12,
        "adequate": 0
    }

    score += shelter_scores[shelter]

    # Winter protection
    protection_scores = {
        "none": 25,
        "limited": 15,
        "sufficient": 0
    }

    score += protection_scores[protection]

    # Temperature
    if temperature < 0:
        score += 20
    elif temperature < 5:
        score += 15
    elif temperature < 10:
        score += 10
    elif temperature < 15:
        score += 5

    # Urgency classification
    if score >= 75:
        return "Critical"
    elif score >= 50:
        return "High"
    elif score >= 25:
        return "Medium"
    else:
        return "Low"


# Generate 1000 fictional scenarios
for _ in range(1000):

    elderly = random.randint(0, 3)
    children = random.randint(0, 3)

    shelter = random.choice(shelter_conditions)
    protection = random.choice(winter_protection_levels)

    temperature = round(random.uniform(-5, 20), 1)

    urgency = assign_urgency(
        elderly,
        children,
        shelter,
        protection,
        temperature
    )

    records.append({
        "elderly_count": elderly,
        "children_under_5": children,
        "shelter_condition": shelter,
        "winter_protection": protection,
        "temperature": temperature,
        "urgency_level": urgency
    })


# Save the dataset
df = pd.DataFrame(records)

df.to_csv(
    "ml/data/urgency_dataset.csv",
    index=False
)

print("Dataset generated successfully!")
print("Total records:", len(df))

print("\nUrgency distribution:")
print(df["urgency_level"].value_counts())

print("\nFirst five records:")
print(df.head())
