import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st

st.set_page_config(page_title="Sales Dashboard", layout="wide")

df = pd.read_csv("sales_data.csv")
df["Date"] = pd.to_datetime(df["Date"])

df["Revenue"] = df["Quantity"] * df["Price"]
df["Profit"] = df["Revenue"] - (df["Quantity"] * df["Cost"])

st.sidebar.title("Filters")
region = st.sidebar.multiselect("Region", df["Region"].unique())
category = st.sidebar.multiselect("Category", df["Category"].unique())

filtered_df = df.copy()

if region:
    filtered_df = filtered_df[filtered_df["Region"].isin(region)]

if category:
    filtered_df = filtered_df[filtered_df["Category"].isin(category)]

st.title("📊 Sales & Revenue Dashboard")

col1, col2, col3 = st.columns(3)

col1.metric("Total Revenue", filtered_df["Revenue"].sum())
col2.metric("Total Profit", filtered_df["Profit"].sum())
col3.metric("Total Sales", filtered_df["Quantity"].sum())

st.subheader("Revenue Trend")
trend = filtered_df.groupby("Date")["Revenue"].sum()
st.line_chart(trend)

st.subheader("Sales by Region")
st.bar_chart(filtered_df.groupby("Region")["Revenue"].sum())

st.subheader("Top Products")
top_products = filtered_df.groupby("Product")["Revenue"].sum().sort_values(ascending=False)
st.bar_chart(top_products)
