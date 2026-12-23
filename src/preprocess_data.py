
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Load dataset
df = pd.read_csv("data/raw/dynamic_pricing_data.csv")

print("DATASET SHAPE:")
print(df.shape)

print("\nMISSING VALUES:")
print(df.isnull().sum())

print("\nDUPLICATE RECORDS:")
print(df.duplicated().sum())

print("\nSTATISTICAL SUMMARY:")
print(df.describe())

# Remove duplicates
df = df.drop_duplicates()

# Save processed dataset
os.makedirs("data/processed", exist_ok=True)

df.to_csv(
    "data/processed/cleaned_pricing_data.csv",
    index=False
)

# Price distribution
plt.figure(figsize=(8, 5))
sns.histplot(df["current_price"], bins=30, kde=True)
plt.title("Current Product Price Distribution")
plt.xlabel("Current Price")
plt.ylabel("Frequency")
plt.savefig("reports/price_distribution.png")
plt.close()

# Demand vs optimal price
plt.figure(figsize=(8, 5))
sns.scatterplot(
    data=df,
    x="demand_score",
    y="optimal_price"
)
plt.title("Demand vs Optimal Price")
plt.savefig("reports/demand_vs_price.png")
plt.close()

print("\nPREPROCESSING COMPLETED!")
print("Cleaned records:", len(df))
print("Saved cleaned dataset successfully!")
