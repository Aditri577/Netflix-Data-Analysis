# Netflix Content Analysis 🎬

A Python-based exploratory data analysis (EDA) project that analyzes the Netflix Movies and TV Shows dataset to uncover trends in content type, country of production, release year, ratings, and genres.

## Overview

This project uses **Pandas** for data cleaning and aggregation and **Matplotlib** for visualization. It generates five charts that summarize key patterns in Netflix's content catalog, saving each as a PNG image for easy sharing and reporting.

## Dataset

The analysis uses the `netflix_titles.csv` dataset, which contains metadata for Netflix movies and TV shows, including:

- `type` – Movie or TV Show
- `director`, `cast` – People involved in the title
- `country` – Country of production
- `release_year` – Year the title was released
- `rating` – Content rating (e.g., TV-MA, PG-13)
- `listed_in` – Genre(s)/category(ies)

> **Note:** Update the file path in the script (`pd.read_csv(...)`) to point to your local copy of `netflix_titles.csv`.

## Features

The script performs the following analyses:

1. **Movies vs TV Shows** – Compares the overall count of movies versus TV shows.
2. **Top Producing Countries** – Identifies the top 10 countries by number of titles produced.
3. **Release Year Trend** – Plots the number of titles released over time as a line chart.
4. **Ratings Analysis** – Shows the distribution of the top 10 content ratings.
5. **Genre Analysis** – Highlights the top 10 most common genre combinations.

## Data Cleaning

Missing values in the following columns are filled with `"Unknown"` before analysis:
- `director`
- `country`
- `cast`

## Requirements

- Python 3.7+
- pandas
- matplotlib

Install dependencies with:

\`\`\`bash
pip install pandas matplotlib
\`\`\`

## Usage

1. Download the `netflix_titles.csv` dataset (e.g., from Kaggle).
2. Update the file path in the script to match your dataset's location.
3. Run the script:

\`\`\`bash
python netflix_analysis.py
\`\`\`

4. On completion, you'll see:

\`\`\`
All graphs saved successfully!
\`\`\`

## Output

The script generates the following PNG files in the project directory:

| File | Description |
|---|---|
| `movies_vs_tvshows.png` | Bar chart comparing movie vs. TV show counts |
| `countries.png` | Bar chart of top 10 content-producing countries |
| `release_trend.png` | Line chart of titles released per year |
| `ratings.png` | Bar chart of top 10 content ratings |
| `genres.png` | Bar chart of top 10 genres |

## Project Structure

\`\`\`
netflix-analysis/
├── netflix_analysis.py
├── netflix_titles.csv
├── movies_vs_tvshows.png
├── countries.png
├── release_trend.png
├── ratings.png
├── genres.png
└── README.md
\`\`\`

## Future Improvements

- Add interactive visualizations using Plotly or Seaborn
- Break down genre analysis by splitting multi-genre entries into individual categories
- Analyze trends by combining `country` and `release_year` for regional insights
- Build a simple dashboard (e.g., with Streamlit) to explore the data interactively

## Author

Aditri Saxena