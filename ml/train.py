

import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)


# 1. Load dataset
df = pd.read_csv("ml/data/urgency_dataset.csv")

# 2. Separate features and target
X = df.drop("urgency_level", axis=1)
y = df["urgency_level"]

# 3. Identify categorical features
categorical_features = [
    "shelter_condition",
    "winter_protection"
]

# 4. Create preprocessing pipeline
preprocessor = ColumnTransformer(
    transformers=[
        (
            "categorical",
            OneHotEncoder(handle_unknown="ignore"),
            categorical_features
        )
    ],
    remainder="passthrough"
)

# 5. Split data
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# 6. Create Random Forest model
model = RandomForestClassifier(
    n_estimators=200,
    random_state=42,
    class_weight="balanced"
)

# 7. Combine preprocessing and model
pipeline = Pipeline([
    ("preprocessor", preprocessor),
    ("classifier", model)
])

# 8. Train model
pipeline.fit(X_train, y_train)

# 9. Make predictions
predictions = pipeline.predict(X_test)

# 10. Evaluate model
accuracy = accuracy_score(y_test, predictions)

print("Model training completed!")
print("\nAccuracy:", round(accuracy * 100, 2), "%")

print("\nClassification Report:")
print(classification_report(
    y_test,
    predictions,
    zero_division=0
))

print("\nConfusion Matrix:")
print(confusion_matrix(
    y_test,
    predictions,
    labels=["Critical", "High", "Medium", "Low"]
))

# 11. Save trained model
joblib.dump(
    pipeline,
    "ml/models/urgency_model.pkl"
)

print("\nModel saved successfully!")
