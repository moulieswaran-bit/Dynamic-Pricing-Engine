
import pandas as pd
import joblib

# Load trained XGBoost model
model = joblib.load("models/xgboost.joblib")

# Load saved feature columns
feature_columns = joblib.load("models/feature_columns.joblib")


def predict_price(
    category,
    current_price,
    competitor_price,
    demand_score,
    inventory,
    seasonal_factor,
    historical_sales,
    unit_cost
):

    # Prepare product data
    product = pd.DataFrame([{
        "current_price": current_price,
        "competitor_price": competitor_price,
        "demand_score": demand_score,
        "inventory": inventory,
        "seasonal_factor": seasonal_factor,
        "historical_sales": historical_sales,
        "unit_cost": unit_cost,
        "category": category
    }])

    # Convert category into numerical columns
    product = pd.get_dummies(product, columns=["category"], dtype=int)

    # Match training columns
    product = product.reindex(
        columns=feature_columns,
        fill_value=0
    )

    # Predict optimal price
    predicted_price = float(model.predict(product)[0])

    # Business rule: minimum 10% profit margin
    minimum_price = unit_cost * 1.10

    # Business rule: maximum 20% price change
    minimum_change_price = current_price * 0.80
    maximum_change_price = current_price * 1.20

    # Apply pricing rules
    final_price = max(
        predicted_price,
        minimum_price,
        minimum_change_price
    )

    final_price = min(final_price, maximum_change_price)

    return round(final_price, 2)


# Test the pricing system
if __name__ == "__main__":

    price = predict_price(
        category="Electronics",
        current_price=1500,
        competitor_price=1450,
        demand_score=0.85,
        inventory=20,
        seasonal_factor=1.2,
        historical_sales=100,
        unit_cost=1000
    )

    print("\nDYNAMIC PRICING RESULT")
    print("----------------------")
    print("Recommended Price: ₹", price)
