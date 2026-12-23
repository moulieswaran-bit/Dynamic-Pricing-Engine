
import pandas as pd
import numpy as np
import joblib
import os

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from xgboost import XGBRegressor

# Load dataset
df = pd.read_csv("data/processed/cleaned_pricing_data.csv")

# Separate features and target
X = df.drop(columns=["product_id", "optimal_price"])
y = df["optimal_price"]

# Convert category into numerical columns
X = pd.get_dummies(X, columns=["category"], dtype=int)

# Save feature column names and order
os.makedirs("models", exist_ok=True)
joblib.dump(X.columns.tolist(), "models/feature_columns.joblib")

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Create models
models = {
    "Random Forest": RandomForestRegressor(
        n_estimators=100,
        random_state=42,
        n_jobs=-1
    ),

    "XGBoost": XGBRegressor(
        n_estimators=100,
        learning_rate=0.1,
        max_depth=5,
        random_state=42,
        n_jobs=-1
    )
}

results = []

# Train and evaluate
for name, model in models.items():

    print(f"\nTraining {name}...")

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    mae = mean_absolute_error(y_test, predictions)
    rmse = np.sqrt(mean_squared_error(y_test, predictions))
    r2 = r2_score(y_test, predictions)

    results.append({
        "Model": name,
        "MAE": mae,
        "RMSE": rmse,
        "R2 Score": r2
    })

    joblib.dump(
        model,
        f"models/{name.lower().replace(' ', '_')}.joblib"
    )

    print("MAE:", round(mae, 2))
    print("RMSE:", round(rmse, 2))
    print("R2 Score:", round(r2, 4))

# Compare models
results_df = pd.DataFrame(results)
os.makedirs("reports", exist_ok=True)
results_df.to_csv("reports/model_comparison.csv", index=False)

print("\nMODEL COMPARISON:")
print(results_df)

print("\nMODEL TRAINING COMPLETED!")
print("FEATURE COLUMNS SAVED!")
