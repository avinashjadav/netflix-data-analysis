# Netflix Data Analysis

import pandas as pd
import matplotlib.pyplot as plt
import os

# -------------------------------
# Debug: Check files
# -------------------------------
print("Current files:", os.listdir())

if not os.path.exists("data/netflix_titles.csv"):
    print("❌ Dataset not found! Make sure path is correct.")
    exit()

# -------------------------------
# Load dataset
# -------------------------------
df = pd.read_csv("data/netflix_titles.csv")

print("\n✅ Dataset loaded successfully!")

# -------------------------------
# Basic Info
# -------------------------------
print("\nDataset Info:")
df.info()

print("\nFirst 5 rows:")
print(df.head())

# -------------------------------
# Data Cleaning
# -------------------------------
df.dropna(subset=['date_added'], inplace=True)

# Convert date_added to datetime
df['date_added'] = pd.to_datetime(df['date_added'], errors='coerce')

# Extract year added
df['year_added'] = df['date_added'].dt.year

# -------------------------------
# Analysis 1: Movies vs TV Shows
# -------------------------------
type_counts = df['type'].value_counts()

print("\nContent Type Count:")
print(type_counts)

plt.figure()
type_counts.plot(kind='bar')
plt.title("Movies vs TV Shows on Netflix")
plt.xlabel("Type")
plt.ylabel("Count")
plt.show()

# -------------------------------
# Analysis 2: Top 10 Countries
# -------------------------------
country_counts = df['country'].value_counts().head(10)

print("\nTop 10 Countries:")
print(country_counts)

plt.figure()
country_counts.plot(kind='bar')
plt.title("Top 10 Countries Producing Content")
plt.xlabel("Country")
plt.ylabel("Count")
plt.xticks(rotation=45)
plt.show()

# -------------------------------
# Analysis 3: Content Added Over Years
# -------------------------------
year_counts = df['year_added'].value_counts().sort_index()

plt.figure()
year_counts.plot(kind='line', marker='o')
plt.title("Content Added Over Years")
plt.xlabel("Year")
plt.ylabel("Number of Shows")
plt.grid()
plt.show()

# -------------------------------
# Analysis 4: Top Genres
# -------------------------------
df['listed_in'] = df['listed_in'].astype(str)
genres = df['listed_in'].str.split(', ').explode()

top_genres = genres.value_counts().head(10)

print("\nTop Genres:")
print(top_genres)

plt.figure()
top_genres.plot(kind='bar')
plt.title("Top 10 Genres on Netflix")
plt.xlabel("Genre")
plt.ylabel("Count")
plt.xticks(rotation=45)
plt.show()

print("\n✅ Analysis Completed Successfully!")