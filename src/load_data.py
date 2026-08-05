import pandas as pd

def load_dataset():
    train = pd.read_csv("data/train.csv")
    transactions = pd.read_csv("data/transactions.csv")
    stores = pd.read_csv("data/stores.csv")
    holidays = pd.read_csv("data/holidays_events.csv")
    oil = pd.read_csv("data/oil.csv")

    print("=" * 60)
    print("Datasets Loaded Successfully")
    print("=" * 60)

    print("Train:", train.shape)
    print("Transactions:", transactions.shape)
    print("Stores:", stores.shape)
    print("Holidays:", holidays.shape)
    print("Oil:", oil.shape)

    return train, transactions, stores, holidays, oil


if __name__ == "__main__":
    load_dataset()