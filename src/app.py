
import streamlit as st
import sys
import os

# Add project root to Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.dynamic_pricing import predict_price

st.set_page_config(
    page_title="Dynamic Pricing Engine",
    page_icon="💰",
    layout="wide"
)

st.title("💰 Dynamic Pricing Engine")
st.subheader("AI-Powered E-commerce Price Optimization")

st.write("Enter product details to calculate the recommended selling price.")

# Product details
col1, col2 = st.columns(2)

with col1:
    category = st.selectbox(
        "Product Category",
        ["Electronics", "Fashion", "Home", "Beauty", "Sports"]
    )

    current_price = st.number_input(
        "Current Price (₹)", min_value=1.0, value=1500.0
    )

    competitor_price = st.number_input(
        "Competitor Price (₹)", min_value=1.0, value=1450.0
    )

    demand_score = st.slider(
        "Demand Score", 0.0, 1.0, 0.85
    )

with col2:
    inventory = st.number_input(
        "Available Inventory", min_value=0, value=20
    )

    seasonal_factor = st.number_input(
        "Seasonal Factor", min_value=0.1, value=1.2
    )

    historical_sales = st.number_input(
        "Historical Sales", min_value=0, value=100
    )

    unit_cost = st.number_input(
        "Product Cost (₹)", min_value=1.0, value=1000.0
    )

if st.button("Calculate Recommended Price", type="primary"):

    if unit_cost > current_price:
        st.warning("Product cost is higher than the current selling price.")

    recommended_price = predict_price(
        category=category,
        current_price=current_price,
        competitor_price=competitor_price,
        demand_score=demand_score,
        inventory=inventory,
        seasonal_factor=seasonal_factor,
        historical_sales=historical_sales,
        unit_cost=unit_cost
    )

    st.divider()

    st.success("Price prediction completed!")

    st.metric(
        label="AI Recommended Selling Price",
        value=f"₹ {recommended_price:,.2f}",
        delta=f"₹ {recommended_price - current_price:,.2f} compared with current price"
    )

    st.metric(
        "Estimated Profit per Product",
        f"₹ {recommended_price - unit_cost:,.2f}"
    )
