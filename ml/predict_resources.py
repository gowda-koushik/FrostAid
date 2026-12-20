

import joblib
import pandas as pd

# Load trained resource model
model = joblib.load("ml/models/resource_model.pkl")


def predict_resources(
    shelter_condition,
    winter_protection,
    shelter_damage,
    lack_of_blankets,
    lack_of_heating,
    cold_exposure,
    water_intrusion
):

    input_data = pd.DataFrame([{
        "shelter_condition": shelter_condition,
        "winter_protection": winter_protection,
        "shelter_damage": shelter_damage,
        "lack_of_blankets": lack_of_blankets,
        "lack_of_heating": lack_of_heating,
        "cold_exposure": cold_exposure,
        "water_intrusion": water_intrusion
    }])

    predictions = model.predict(input_data)[0]

    resource_names = [
        "blankets",
        "winter_clothing",
        "temporary_shelter",
        "shelter_repair",
        "heating_support",
        "waterproofing_support"
    ]

    recommendations = {}

    for name, prediction in zip(
        resource_names,
        predictions
    ):
        recommendations[name] = bool(prediction)

    return recommendations

if __name__ == "__main__":

    result = predict_resources(
        shelter_condition="poor",
        winter_protection="none",
        shelter_damage=1,
        lack_of_blankets=1,
        lack_of_heating=1,
        cold_exposure=1,
        water_intrusion=1
    )

    print("Resource Recommendation Result:")

    for resource, recommended in result.items():

        if recommended:
            print(f"{resource}: Recommended")
        else:
            print(f"{resource}: Not required")
