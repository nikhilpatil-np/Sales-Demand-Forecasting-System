# Sales Demand Forecasting System – Technical Report

## Project Overview

The Sales Demand Forecasting System predicts future sales using historical retail sales data. The project combines multiple datasets such as store information, transactions, holidays, and oil prices to improve prediction accuracy.

---

# Problem Statement

Retail businesses need accurate demand forecasting to avoid stock shortages and overstock situations. This project helps estimate future sales using machine learning.

---

# Dataset

The project uses five datasets:

- train.csv
- transactions.csv
- stores.csv
- holidays_events.csv
- oil.csv

After preprocessing, all datasets are merged into a single dataset for model training.

---

# Data Preprocessing

The preprocessing steps include:

- Handling missing values
- Removing duplicate records
- Converting date columns
- Merging datasets
- Feature engineering
- One-Hot Encoding
- Date feature extraction

---

# Machine Learning Models

Three regression models were trained.

### Linear Regression

Baseline regression model.

### Random Forest Regressor

Tree-based ensemble learning model.

### XGBoost Regressor

Gradient boosting algorithm used as the final model.

---

# Model Performance

| Model | MAE | RMSE | R² Score |
|-------|------|------|----------|
| Linear Regression | 7.61 | 8.90 | 0.8848 |
| Random Forest | 7.83 | 9.24 | 0.8759 |
| XGBoost | 7.51 | 8.71 | **0.8898** |

The XGBoost model achieved the best performance and was selected as the final model.

---

# Deployment

The trained model is deployed using Streamlit.

Users can:

- View sample data
- Select an input row
- Predict sales
- View prediction results

---

# Future Improvements

- Prophet Forecasting
- ARIMA Model
- LSTM Model
- Confidence Interval Prediction
- Interactive Business Dashboard
- Cloud Deployment

---

# Conclusion

The Sales Demand Forecasting System demonstrates a complete machine learning workflow from data preprocessing to deployment. The project can be extended for real-world retail demand forecasting applications.