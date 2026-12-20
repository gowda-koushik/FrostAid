

import joblib
import pandas as pd

# Load the trained model
model = joblib.load("ml/models/urgency_model.pkl")


def predict_urgency(
    elderly_count,
    children_under_5,
    shelter_condition,
    winter_protection,
    temperature
):

    input_data = pd.DataFrame([{
        "elderly_count": elderly_count,
        "children_under_5": children_under_5,
        "shelter_condition": shelter_condition,
        "winter_protection": winter_protection,
        "temperature": temperature
    }])

    prediction = model.predict(input_data)[0]

    probabilities = model.predict_proba(input_data)[0]

    confidence = max(probabilities)

    return {
        "predicted_urgency": prediction,
        "confidence": round(float(confidence), 3)
    }


if __name__ == "__main__":

    result = predict_urgency(
        elderly_count=1,
        children_under_5=2,
        shelter_condition="temporary",
        winter_protection="limited",
        temperature=5
    )

    print("ML Prediction Result:")
    print(result)