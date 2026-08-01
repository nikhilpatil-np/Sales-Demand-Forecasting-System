import pandas as pd

train = pd.read_csv("data/train.csv")

print("Before Cleaning:", train.shape)

# Convert date to datetime
train["date"] = pd.to_datetime(train["date"])

# Remove duplicates
train.drop_duplicates(inplace=True)

# Fill missing values
train.ffill(inplace=True)

print("\nMissing Values After Cleaning:")
print(train.isnull().sum())

print("\nAfter Cleaning:", train.shape)

train.to_csv("data/train_cleaned.csv", index=False)

print("\ntrain_cleaned.csv saved successfully.")