import pandas as pd
import matplotlib.pyplot as plt

# Load Dataset
df = pd.read_csv('/Users/aditrisaxena/Downloads/netflix_titles.csv')

# Data Cleaning
df["director"] = df["director"].fillna("Unknown")
df["country"] = df["country"].fillna("Unknown")
df["cast"] = df["cast"].fillna("Unknown")

# ==========================
# 1. Movies vs TV Shows
# ==========================
df["type"].value_counts().plot(kind="bar")

plt.title("Movies vs TV Shows on Netflix")
plt.xlabel("Content Type")
plt.ylabel("Count")

plt.tight_layout()
plt.savefig("movies_vs_tvshows.png")
plt.close()

# ==========================
# 2. Top Countries
# ==========================
top_countries = df["country"].value_counts().head(10)

top_countries.plot(kind="bar")

plt.title("Top 10 Content Producing Countries")
plt.xlabel("Country")
plt.ylabel("Number of Titles")

plt.tight_layout()
plt.savefig("countries.png")
plt.close()

# ==========================
# 3. Release Year Trend
# ==========================
release_trend = df["release_year"].value_counts().sort_index()

release_trend.plot(kind="line")

plt.title("Netflix Content Release Trend")
plt.xlabel("Year")
plt.ylabel("Number of Titles")

plt.tight_layout()
plt.savefig("release_trend.png")
plt.close()

# ==========================
# 4. Ratings Analysis
# ==========================
df["rating"].value_counts().head(10).plot(kind="bar")

plt.title("Top Ratings on Netflix")
plt.xlabel("Rating")
plt.ylabel("Count")

plt.tight_layout()
plt.savefig("ratings.png")
plt.close()

# ==========================
# 5. Genre Analysis
# ==========================
df["listed_in"].value_counts().head(10).plot(kind="bar")

plt.title("Top Genres on Netflix")
plt.xlabel("Genre")
plt.ylabel("Count")

plt.tight_layout()
plt.savefig("genres.png")
plt.close()

print("All graphs saved successfully!")
