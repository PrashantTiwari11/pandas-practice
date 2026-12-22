"""
64_str_dummies_multilabel.py
Topic: Splitting Multi-Label Strings into Binary Indicators with .str.get_dummies()
"""

import pandas as pd

movies = pd.DataFrame({
    "Title": ["Inception", "Interstellar", "The Dark Knight", "Dune"],
    "Genres": ["Sci-Fi|Thriller", "Sci-Fi|Drama", "Action|Thriller", "Sci-Fi|Action|Drama"]
})

# 1. Expand pipe-separated multi-label text directly into 0/1 indicator columns
genre_dummies = movies["Genres"].str.get_dummies(sep="|")

# 2. Combine back with original titles
encoded_movies = pd.concat([movies[["Title"]], genre_dummies], axis=1)
print("Multi-Label Encoded Movies:\n", encoded_movies)

# 3. Count how many movies belong to each genre
print("\nMovie Count per Genre:\n", genre_dummies.sum().sort_values(ascending=False))
