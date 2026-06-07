import pandas as pd
import streamlit as st
import plotly.express as px

st.set_page_config(page_title="Superstore Sales Dashboard", layout="wide")

st.title("Superstore Sales Dashboard")

df = pd.read_csv("train.csv")

df["Order Date"] = pd.to_datetime(df["Order Date"], dayfirst=True)

st.sidebar.header("Filters")

selected_region = st.sidebar.multiselect("Select Region", options=df["Region"].unique(), default=df["Region"].unique())
selected_category = st.sidebar.multiselect("Select Category", options=df["Category"].unique(), default=df["Category"].unique())

df["Year"] = df["Order Date"].dt.year
selected_year = st.sidebar.multiselect("Select Year", options=sorted(df["Year"].unique()), default=sorted(df["Year"].unique()))

selected_state = st.sidebar.multiselect("Select State", options=sorted(df["State"].unique()), default=df["State"].unique())

filtered_df = df[
    (df["Region"].isin(selected_region)) &
    (df["Category"].isin(selected_category)) &
    (df["Year"].isin(selected_year)) &
    (df["State"].isin(selected_state))
]

st.subheader("Key Performance Indicators")

total_revenue = filtered_df["Sales"].sum()
total_orders = filtered_df["Order ID"].nunique()
total_customers = filtered_df["Customer ID"].nunique()
total_products_sold = filtered_df["Product ID"].nunique()

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Revenue", f"${total_revenue:,.2f}")

with col2:
    st.metric("Total Orders", f"{total_orders:,}")

with col3:
    st.metric("Total Customers", f"{total_customers:,}")

with col4:
    st.metric("Total Products", f"{total_products_sold:,}")

st.subheader("Revenue Trend")

monthly_sales = (
    filtered_df.groupby(filtered_df["Order Date"].dt.to_period("M"))["Sales"]
    .sum()
    .reset_index()
)
monthly_sales["Order Date"] = monthly_sales["Order Date"].astype(str)
fig_trend = px.line(monthly_sales, x="Order Date", y="Sales", title="Monthly Revenue Trend")
st.plotly_chart(fig_trend, use_container_width=True)

st.subheader("Sales by Region")

region_sales = (
    filtered_df.groupby("Region")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .reset_index()
)
fig_region = px.bar(region_sales, x="Region", y="Sales", title="Sales by Region", color="Region")
st.plotly_chart(fig_region, use_container_width=True)

st.subheader("Sales by Category")

category_sales = (
    filtered_df.groupby("Category")["Sales"]
    .sum()
    .reset_index()
)
fig_category = px.pie(category_sales, values="Sales", names="Category", title="Sales by Category")
st.plotly_chart(fig_category, use_container_width=True)

st.subheader("Top 10 Products")

top_products = (
    filtered_df.groupby("Product Name")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)
fig_products = px.bar(top_products, x="Sales", y="Product Name", orientation="h", title="Top 10 Products by Revenue", color="Product Name")
st.plotly_chart(fig_products, use_container_width=True)
