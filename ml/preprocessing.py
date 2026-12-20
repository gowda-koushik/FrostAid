


import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer


# 1. Load dataset
df = pd.read_csv("ml/data/urgency_dataset.csv")

# 2. Separate input features and target
X = df.drop("urgency_level", axis=1)
y = df["urgency_level"]

# 3. Identify categorical columns
categorical_features = [
    "shelter_condition",
    "winter_protection"
]

# 4. Create encoder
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
    random_state=42,
    stratify=y
)

# 6. Fit encoder only on training data
X_train_encoded = preprocessor.fit_transform(X_train)

# 7. Transform test data
X_test_encoded = preprocessor.transform(X_test)

print("Data preprocessing completed!")

print("Training records:", X_train_encoded.shape[0])
print("Testing records:", X_test_encoded.shape[0])

print("Training features:", X_train_encoded.shape[1])

print("\nEncoded training data:")
print(X_train_encoded[:5].toarray()
      if hasattr(X_train_encoded, "toarray")
      else X_train_encoded[:5])
