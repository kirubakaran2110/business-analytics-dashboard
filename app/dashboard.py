import sys
import os

# Fix path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import streamlit as st
import pandas as pd
from src.data_preprocessing import load_and_clean_data
from src.utils import load_model

# Page config
st.set_page_config(page_title="Business Dashboard", layout="wide")

# Load data
df = load_and_clean_data("data/sales.csv")
model = load_model()

# ================= SIDEBAR =================
st.sidebar.title("🔍 Filters")

region = st.sidebar.selectbox("Select Region", df['Region'].unique())
product = st.sidebar.selectbox("Select Product", df['Product'].unique())

filtered_df = df[(df['Region'] == region) & (df['Product'] == product)]

# ================= TITLE =================
st.title("📊 Business Intelligence Dashboard")

# ================= KPIs =================
col1, col2, col3 = st.columns(3)

col1.metric("💰 Total Sales", int(filtered_df['Sales'].sum()))
col2.metric("📈 Total Profit", int(filtered_df['Profit'].sum()))
col3.metric("📊 Avg Sales", int(filtered_df['Sales'].mean()))

# ================= CHARTS =================
col4, col5 = st.columns(2)

with col4:
    st.subheader("📉 Sales Trend")
    st.line_chart(filtered_df.set_index('Month')['Sales'])

with col5:
    st.subheader("📦 Profit by Product")
    st.bar_chart(df.groupby('Product')['Profit'].sum())

# ================= PREDICTION =================
st.subheader("🔮 Sales Prediction")

month = st.slider("Select Month", 1, 12)

prediction = model.predict([[month]])
st.success(f"Predicted Sales: {int(prediction[0])}")

# ================= INSIGHTS =================
st.subheader("🧠 Business Insights")

top_region = df.groupby('Region')['Sales'].sum().idxmax()
top_product = df.groupby('Product')['Sales'].sum().idxmax()

st.write(f"• Top performing region: **{top_region}**")
st.write(f"• Best selling product: **{top_product}**")
st.write("• Sales show an increasing trend over months")
st.write("• Profit margins are stable across products")