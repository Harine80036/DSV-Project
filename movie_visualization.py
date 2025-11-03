import pandas as pd
import matplotlib.pyplot as plt
import os

# Load dataset
file_path = (r"C:\Users\User\Downloads\15 Lowest-Grossing Movies Of All Time.xlsx")
df = pd.read_excel(file_path)

# Drop rows with missing year or genre
df = df.dropna(subset=['Year', 'Genres'])

# Split multiple genres (e.g. "Drama, Thriller")
df['Genres'] = df['Genres'].astype(str).str.split(', ')

# Explode the list into separate rows (so each genre counts once per movie)
df_exploded = df.explode('Genres')

# Count number of movies per genre per year
genre_counts = df_exploded.groupby(['Year', 'Genres']).size().unstack(fill_value=0)

# Plot a stacked bar chart
plt.figure(figsize=(10,6))
genre_counts.plot(kind='bar', stacked=True, figsize=(10,6), colormap='tab10')

plt.title("Genre Count by Year", fontsize=14, weight='bold')
plt.xlabel("Year")
plt.ylabel("Count")
plt.legend(title="Genre", bbox_to_anchor=(1.05, 1), loc='upper left')
plt.tight_layout()
plt.show()
