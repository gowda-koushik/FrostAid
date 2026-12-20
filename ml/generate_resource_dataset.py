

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


def recommend_resources(
    shelter,
    protection,
    shelter_damage,
    lack_of_blankets,
    lack_of_heating,
    cold_exposure,
    water_intrusion
):

    return {
        "blankets": int(
            lack_of_blankets or protection == "none"
        ),

        "winter_clothing": int(
            protection == "none" or protection == "limited"
        ),

        "temporary_shelter": int(
            shelter == "none" or shelter == "poor"
        ),

        "shelter_repair": int(
            shelter_damage or water_intrusion
        ),

        "heating_support": int(
            lack_of_heating or cold_exposure
        ),

        "waterproofing_support": int(
            water_intrusion
        )
    }


for _ in range(1200):

    shelter = random.choice(shelter_conditions)
    protection = random.choice(winter_protection_levels)

    shelter_damage = random.choice([0, 1])
    lack_of_blankets = random.choice([0, 1])
    lack_of_heating = random.choice([0, 1])
    cold_exposure = random.choice([0, 1])
    water_intrusion = random.choice([0, 1])

    recommendations = recommend_resources(
        shelter,
        protection,
        shelter_damage,
        lack_of_blankets,
        lack_of_heating,
        cold_exposure,
        water_intrusion
    )

    records.append({
        "shelter_condition": shelter,
        "winter_protection": protection,
        "shelter_damage": shelter_damage,
        "lack_of_blankets": lack_of_blankets,
        "lack_of_heating": lack_of_heating,
        "cold_exposure": cold_exposure,
        "water_intrusion": water_intrusion,
        **recommendations
    })


df = pd.DataFrame(records)

df.to_csv(
    "ml/data/resource_dataset.csv",
    index=False
)

print("Resource dataset generated successfully!")
print("Total records:", len(df))

print("\nDataset preview:")
print(df.head())

print("\nResource recommendation distribution:")
print(df.iloc[:, 7:].sum())
