
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Nesto Hypermart Dashboard", layout="wide")

st.title("🛒 Nesto Hypermart Dubai - Sales Analysis")

# Load data
@st.cache_data
def load_data():
    return pd.read_csv('nesto_sales_data.csv')

df = load_data()

# Sidebar Filters
st.sidebar.header("Filter Options")
selected_cat = st.sidebar.multiselect("Select Category", options=df['Product Category'].unique(), default=df['Product Category'].unique())
df_filtered = df[df['Product Category'].isin(selected_cat)]

# Metrics
col1, col2, col3 = st.columns(3)
col1.metric("Total Sales (AED)", f"{df_filtered['Sales (AED)'].sum():,.2f}")
col2.metric("Total Transactions", len(df_filtered))
col3.metric("Avg. Basket Value", f"{df_filtered['Sales (AED)'].mean():,.2f}")

# Layout
c1, c2 = st.columns(2)

with c1:
    st.subheader("Sales by Product Category")
    fig_pie = px.pie(df_filtered, values='Sales (AED)', names='Product Category', hole=0.4)
    st.plotly_chart(fig_pie, use_container_width=True)

with c2:
    st.subheader("Customer Segmentation Distribution")
    fig_bar = px.bar(df_filtered.groupby('Customer Segmentation').size().reset_index(name='Count'), 
                     x='Customer Segmentation', y='Count', color='Customer Segmentation')
    st.plotly_chart(fig_bar, use_container_width=True)

st.subheader("Recent Transactions")
st.dataframe(df_filtered.sort_values(by='Transaction Date', ascending=False), use_container_width=True)
