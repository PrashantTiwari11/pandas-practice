"""
83_str_normalize_unicode_cleanup.py
Topic: Unicode Normalization and Accented Text Cleanup with .str.normalize()
"""

import pandas as pd

df = pd.DataFrame({
    "Raw_Name": ["Café", "naïve", "résumé", "São Paulo", "Zürich"]
})

# Decompose Unicode characters (NFKD), encode to ASCII ignoring accents, decode back
df["ASCII_Clean"] = (
    df["Raw_Name"]
    .str.normalize("NFKD")
    .str.encode("ascii", errors="ignore")
    .str.decode("utf-8")
)

# Create URL-safe slugs
df["Slug"] = df["ASCII_Clean"].str.lower().str.replace(r"\s+", "-", regex=True)

print("Normalized Unicode & URL Slugs:\n", df)
