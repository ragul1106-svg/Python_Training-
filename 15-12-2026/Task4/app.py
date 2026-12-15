"""Bonus Challenge: Minimal Streamlit app displaying two key churn charts."""

import os
import streamlit as st

st.set_page_config(page_title="Telco Churn Insights", layout="wide")
st.title("Telco Customer Churn — Key Visualisations")
st.markdown("Displaying two core charts from `Task3/reports/figures/`.")

FIG_DIR = os.path.join(os.path.dirname(__file__), "..", "Task3", "reports", "figures")

col1, col2 = st.columns(2)
with col1:
    st.subheader("1. Churn Rate by Contract Type")
    st.image(os.path.join(FIG_DIR, "1_churn_by_contract_bar.png"), use_container_width=True)
    st.caption("Month-to-month customers churn at 42.7%, nearly 4x higher than 1-year contracts.")

with col2:
    st.subheader("2. Churn Rate Trend by Tenure")
    st.image(os.path.join(FIG_DIR, "4_churn_by_tenure_line.png"), use_container_width=True)
    st.caption("Churn drops from 47.4% in the first 12 months down to 6.6% after 5+ years.")
