import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

print("=" * 60)
print("MODEL EVALUATION")
print("=" * 60)

# Load dataset
df = pd.read_csv("data/feature_engineered.csv")

# Features & Target
X = df.drop("sales", axis=1)
y = df["sales"]

# Split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Load saved model
model = joblib.load("models/best_model.pkl")

# Prediction
predictions = model.predict(X_test)

# Metrics
mae = mean_absolute_error(y_test, predictions)
mse = mean_squared_error(y_test, predictions)
rmse = mse ** 0.5
r2 = r2_score(y_test, predictions)

print("\nModel Evaluation Results")
print("-" * 40)
print(f"MAE  : {mae:.2f}")
print(f"MSE  : {mse:.2f}")
print(f"RMSE : {rmse:.2f}")
print(f"R²   : {r2:.4f}")

# Save predictions
results = X_test.copy()
results["Actual Sales"] = y_test.values
results["Predicted Sales"] = predictions

results.to_csv(
    "predictions/model_predictions.csv",
    index=False
)

print("\nPrediction file saved:")
print("predictions/model_predictions.csv")