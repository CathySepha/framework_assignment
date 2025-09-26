import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("metadata.csv")
df["publish_time"] = pd.to_datetime(df["publish_time"], errors="coerce")
df["year"] = df["publish_time"].dt.year

st.title("CORD-19 Data Explorer")
st.write("Interactive exploration of COVID-19 research papers")

# Select year range
min_year, max_year = int(df["year"].min()), int(df["year"].max())
year_range = st.slider("Select Year Range:", min_year, max_year, (2020, 2021))
filtered = df[(df["year"] >= year_range[0]) & (df["year"] <= year_range[1])]

# Show data sample
st.dataframe(filtered.head())

# Visualization
year_counts = filtered["year"].value_counts().sort_index()
fig, ax = plt.subplots()
ax.bar(year_counts.index, year_counts.values)
ax.set_title("Publications by Year")
st.pyplot(fig)
