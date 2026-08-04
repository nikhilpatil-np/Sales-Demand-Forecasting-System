import pandas as pd
import joblib

print("=" * 60)
print("SALES PREDICTION")
print("=" * 60)

# Load trained model
model = joblib.load("models/best_model.pkl")

# Load feature engineered data
df = pd.read_csv("data/feature_engineered.csv")

# Sample record
sample = df.drop("sales", axis=1).iloc[[0]]

prediction = model.predict(sample)

print("\nPredicted Sales:")
print(round(prediction[0], 2))