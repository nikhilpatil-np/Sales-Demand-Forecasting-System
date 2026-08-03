import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from xgboost import XGBRegressor

print("=" * 60)
print("MODEL TRAINING")
print("=" * 60)

# Load feature engineered dataset
df = pd.read_csv("data/feature_engineered.csv")

print("\nDataset Shape:", df.shape)

# Separate Features and Target
X = df.drop("sales", axis=1)
y = df["sales"]

# Train-Test Split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print("\nTraining Samples :", X_train.shape[0])
print("Testing Samples  :", X_test.shape[0])

# Models
models = {
    "Linear Regression": LinearRegression(),
    "Random Forest": RandomForestRegressor(
        n_estimators=100,
        random_state=42
    ),
    "XGBoost": XGBRegressor(
        n_estimators=100,
        learning_rate=0.1,
        max_depth=6,
        random_state=42
    )
}

best_model = None
best_score = -1

print("\nTraining Models...\n")

for name, model in models.items():

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    mae = mean_absolute_error(y_test, predictions)
    mse = mean_squared_error(y_test, predictions)
    rmse = mse ** 0.5
    r2 = r2_score(y_test, predictions)

    print("=" * 60)
    print(name)
    print("=" * 60)
    print(f"MAE  : {mae:.2f}")
    print(f"MSE  : {mse:.2f}")
    print(f"RMSE : {rmse:.2f}")
    print(f"R²   : {r2:.4f}")

    if r2 > best_score:
        best_score = r2
        best_model = model
        best_model_name = name

# Save Best Model
joblib.dump(best_model, "models/best_model.pkl")

print("\n" + "=" * 60)
print("Best Model :", best_model_name)
print("Best R²    :", round(best_score, 4))
print("Model saved to models/best_model.pkl")
print("=" * 60)