

import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.multioutput import MultiOutputClassifier
from sklearn.metrics import classification_report, accuracy_score


# 1. Load dataset
df = pd.read_csv("ml/data/resource_dataset.csv")


# 2. Separate input features and output labels
X = df.iloc[:, :7]

y = df.iloc[:, 7:]


# 3. Identify categorical features
categorical_features = [
    "shelter_condition",
    "winter_protection"
]


# 4. Preprocess categorical data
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


# 5. Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)


# 6. Create Random Forest model
random_forest = RandomForestClassifier(
    n_estimators=200,
    random_state=42
)


# 7. Create Multi-Output classifier
model = MultiOutputClassifier(random_forest)


# 8. Create complete pipeline
pipeline = Pipeline([
    ("preprocessor", preprocessor),
    ("classifier", model)
])


# 9. Train model
pipeline.fit(X_train, y_train)


# 10. Generate predictions
predictions = pipeline.predict(X_test)


# 11. Evaluate model
print("Resource model training completed!")

print("\nOverall exact-match accuracy:")
print(round(accuracy_score(y_test, predictions) * 100, 2), "%")


print("\nIndividual resource classification reports:")

for index, resource in enumerate(y.columns):

    print(f"\n{resource}:")

    print(
        classification_report(
            y_test.iloc[:, index],
            predictions[:, index],
            zero_division=0
        )
    )


# 12. Save trained model
joblib.dump(
    pipeline,
    "ml/models/resource_model.pkl"
)

print("\nResource model saved successfully!")
