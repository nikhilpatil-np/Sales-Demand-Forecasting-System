import pandas as pd

files = [
    "train.csv",
    "transactions.csv",
    "stores.csv",
    "holidays_events.csv",
    "oil.csv"
]

for file in files:
    print("=" * 40)
    print(file)

    df = pd.read_csv(f"data/{file}")

    print(df.head())
    print(df.shape)