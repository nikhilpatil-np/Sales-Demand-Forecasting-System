import pandas as pd

datasets = {
    "Train": pd.read_csv("data/train.csv"),
    "Transactions": pd.read_csv("data/transactions.csv"),
    "Stores": pd.read_csv("data/stores.csv"),
    "Holidays": pd.read_csv("data/holidays_events.csv"),
    "Oil": pd.read_csv("data/oil.csv")
}

for name, df in datasets.items():
    print("=" * 60)
    print(name)
    print("=" * 60)

    print("\nShape:")
    print(df.shape)

    print("\nColumns:")
    print(df.columns.tolist())

    print("\nData Types:")
    print(df.dtypes)

    print("\nMissing Values:")
    print(df.isnull().sum())

    print("\nDuplicate Rows:")
    print(df.duplicated().sum())

    print("\nSummary Statistics:")
    print(df.describe(include="all"))