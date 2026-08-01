import pandas as pd

train = pd.read_csv("data/train_cleaned.csv")
stores = pd.read_csv("data/stores.csv")
transactions = pd.read_csv("data/transactions.csv")
holidays = pd.read_csv("data/holidays_events.csv")
oil = pd.read_csv("data/oil.csv")

# Merge stores
merged = train.merge(
    stores,
    on="store_nbr",
    how="left"
)

# Merge transactions
merged = merged.merge(
    transactions,
    on=["date", "store_nbr"],
    how="left"
)

# Merge holidays
merged = merged.merge(
    holidays,
    on="date",
    how="left"
)

# Merge oil prices
merged = merged.merge(
    oil,
    on="date",
    how="left"
)

print("\nMerged Dataset Shape:")
print(merged.shape)

print("\nFirst Five Rows:")
print(merged.head())

merged.to_csv("data/final_dataset.csv", index=False)

print("\nfinal_dataset.csv created successfully.")