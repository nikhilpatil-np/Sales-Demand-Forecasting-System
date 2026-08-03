import pandas as pd

print("=" * 60)
print("FEATURE ENGINEERING")
print("=" * 60)

# Load merged dataset
df = pd.read_csv("data/final_dataset.csv")

print("\nOriginal Dataset Shape:", df.shape)

# Convert date column
df["date"] = pd.to_datetime(df["date"])

# Create date-based features
df["year"] = df["date"].dt.year
df["month"] = df["date"].dt.month
df["day"] = df["date"].dt.day
df["day_of_week"] = df["date"].dt.dayofweek
df["week_of_year"] = df["date"].dt.isocalendar().week.astype(int)

print("\nDate features created successfully.")

# Find categorical columns that exist
categorical_columns = []

for col in ["family", "city", "type_x", "type_y"]:
    if col in df.columns:
        categorical_columns.append(col)

print("\nEncoding Columns:", categorical_columns)

# One-hot encoding
df = pd.get_dummies(
    df,
    columns=categorical_columns,
    drop_first=True
)

# Drop unnecessary columns
drop_columns = [
    "date",
    "state",
    "locale",
    "locale_name",
    "description",
    "transferred"
]

existing_columns = [col for col in drop_columns if col in df.columns]

df.drop(columns=existing_columns, inplace=True)

print("\nDropped Columns:", existing_columns)

# Fill missing values
df.ffill(inplace=True)
df.bfill(inplace=True)

# Save processed dataset
df.to_csv("data/feature_engineered.csv", index=False)

print("\nFeature engineering completed successfully.")
print("Final Dataset Shape:", df.shape)

print("\nFirst 5 Rows:")
print(df.head())

print("\nFeature-engineered dataset saved as:")
print("data/feature_engineered.csv")