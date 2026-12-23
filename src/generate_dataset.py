
import pandas as pd
import numpy as np
import os

# Reproducible dataset
np.random.seed(42)

# Number of records
n = 5000

# Generate product data
data = {
    "product_id": range(1001, 1001 + n),

    "category": np.random.choice(
        ["Electronics", "Clothing", "Home", "Beauty", "Sports"],
        n
    ),

    "current_price": np.random.uniform(100, 10000, n).round(2),

    "competitor_price": np.random.uniform(100, 10000, n).round(2),

    "demand_score": np.random.uniform(0, 100, n).round(2),

    "inventory": np.random.randint(1, 500, n),

    "seasonal_factor": np.random.uniform(0.5, 2.0, n).round(2),

    "historical_sales": np.random.randint(1, 1000, n),

    "unit_cost": np.random.uniform(50, 5000, n).round(2)
}

df = pd.DataFrame(data)

# Calculate recommended price
demand_effect = (df["demand_score"] - 50) * 0.002
stock_effect = np.where(df["inventory"] < 50, 0.08, -0.03)
season_effect = (df["seasonal_factor"] - 1) * 0.10

recommended = (
    df["current_price"] *
    (1 + demand_effect + stock_effect + season_effect)
)

# Apply competitor pricing influence
recommended = 0.7 * recommended + 0.3 * df["competitor_price"]

# Maintain minimum profit margin
minimum_price = df["unit_cost"] * 1.10

df["optimal_price"] = np.maximum(
    recommended, minimum_price
).round(2)

# Save dataset
os.makedirs("data/raw", exist_ok=True)

df.to_csv(
    "data/raw/dynamic_pricing_data.csv",
    index=False
)

print("Dataset generated successfully!")
print("Total records:", len(df))
print("\nDataset preview:")
print(df.head())

print("\nDataset information:")
print(df.info())
