
import streamlit as st
import pandas as pd
import plotly.express as px

st.title("Sales & Revenue Dashboard")
file = st.file_uploader("Upload CSV/Excel", type=["csv","xlsx"])

if file:
    df = pd.read_csv(file) if file.name.endswith("csv") else pd.read_excel(file)
    if "Revenue" not in df.columns:
        df["Revenue"] = df["Quantity"] * df["Unit Price"]

    st.metric("Total Revenue", f"{df['Revenue'].sum():,.2f}")
    st.metric("Total Sales", len(df))

    trend = df.groupby("Order Date")["Revenue"].sum().reset_index()
    st.plotly_chart(px.line(trend, x="Order Date", y="Revenue"))

    top = df.groupby("Product")["Revenue"].sum().reset_index()
    st.plotly_chart(px.bar(top, x="Product", y="Revenue"))
