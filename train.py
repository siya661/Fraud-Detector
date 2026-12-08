
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

# 1. Load dataset
data = pd.read_csv("dataset.csv")

print("Dataset loaded successfully!")
print(data.head())

# 2. Select features and target
X = data[
    [
        "amount",
        "transaction_type",
        "account_age_days",
        "transactions_last_24h",
        "location_match"
    ]
]

y = data["is_fraud"]

# 3. Prepare categorical and numerical features
categorical_features = ["transaction_type"]

preprocessor = ColumnTransformer(
    transformers=[
        ("category", OneHotEncoder(handle_unknown="ignore"),
         categorical_features)
    ],
    remainder="passthrough"
)

# 4. Create machine learning pipeline
model = Pipeline(
    steps=[
        ("preprocessor", preprocessor),
        ("classifier", RandomForestClassifier(
            n_estimators=100,
            random_state=42,
            class_weight="balanced"
        ))
    ]
)

# 5. Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.25,
    random_state=42,
    stratify=y
)

# 6. Train model
print("\nTraining FRAUD GUARD AI...")
model.fit(X_train, y_train)

# 7. Evaluate model
predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)

print("\nModel training completed!")
print("Accuracy:", round(accuracy * 100, 2), "%")

print("\nClassification Report:")
print(classification_report(y_test, predictions, zero_division=0))

# 8. Save trained model
joblib.dump(model, "fraud_model.pkl")

print("\nModel saved as fraud_model.pkl")
