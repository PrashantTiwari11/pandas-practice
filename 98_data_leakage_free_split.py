"""
98_data_leakage_free_split.py
Topic: Reproducible Train/Validation/Test Splits for ML Datasets in Pandas
"""

import pandas as pd

df = pd.DataFrame({
    "Sample_ID": range(1, 21),
    "Feature_X": [x * 1.5 for x in range(1, 21)],
    "Label": [0, 1] * 10
})

# Shuffle reproducibly using sample(frac=1, random_state=...)
shuffled = df.sample(frac=1.0, random_state=42).reset_index(drop=True)

n = len(shuffled)
train_end = int(n * 0.70)
val_end = int(n * 0.85)

train_df = shuffled.iloc[:train_end].copy()
val_df = shuffled.iloc[train_end:val_end].copy()
test_df = shuffled.iloc[val_end:].copy()

print(f"Total rows: {n}")
print(f"Train rows: {len(train_df)} | Val rows: {len(val_df)} | Test rows: {len(test_df)}")

# Verify zero overlap between splits
assert set(train_df["Sample_ID"]).isdisjoint(val_df["Sample_ID"])
assert set(train_df["Sample_ID"]).isdisjoint(test_df["Sample_ID"])
assert set(val_df["Sample_ID"]).isdisjoint(test_df["Sample_ID"])
print("Disjoint split check passed with zero data leakage!")
