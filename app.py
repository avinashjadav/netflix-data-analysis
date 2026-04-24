import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("data/netflix_titles.csv")

# Title
st.title("📺 Netflix Data Analysis Dashboard")

# Sidebar filters
st.sidebar.header("Filter Data")

country = st.sidebar.selectbox(
    "Select Country",
    ["All"] + list(df['country'].dropna().unique())
)

content_type = st.sidebar.selectbox(
    "Select Type",
    ["All"] + list(df['type'].unique())
)

# Apply filters
filtered_df = df.copy()

if country != "All":
    filtered_df = filtered_df[filtered_df['country'] == country]

if content_type != "All":
    filtered_df = filtered_df[filtered_df['type'] == content_type]

# Show data
st.subheader("Filtered Data")
st.write(filtered_df.head())

# -------------------------------
# Chart 1: Movies vs TV Shows
# -------------------------------
st.subheader("Content Type Distribution")
type_counts = filtered_df['type'].value_counts()

fig1, ax1 = plt.subplots()
type_counts.plot(kind='bar', ax=ax1)
st.pyplot(fig1)

# -------------------------------
# Chart 2: Top Countries
# -------------------------------
st.subheader("Top Countries")
country_counts = filtered_df['country'].value_counts().head(10)

fig2, ax2 = plt.subplots()
country_counts.plot(kind='bar', ax=ax2)
st.pyplot(fig2)

# -------------------------------
# Chart 3: Year-wise Trend
# -------------------------------
filtered_df['date_added'] = pd.to_datetime(filtered_df['date_added'], errors='coerce')
filtered_df['year_added'] = filtered_df['date_added'].dt.year

year_counts = filtered_df['year_added'].value_counts().sort_index()

st.subheader("Content Added Over Years")

fig3, ax3 = plt.subplots()
year_counts.plot(kind='line', ax=ax3)
st.pyplot(fig3)

st.success("Dashboard Loaded Successfully 🚀")