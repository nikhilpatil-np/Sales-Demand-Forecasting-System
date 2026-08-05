# 📈 Sales Demand Forecasting System

## Industry Domain

Retail | E-commerce | Inventory & Supply Chain

---

# Project Overview

The Sales Demand Forecasting System is an end-to-end Machine Learning project developed to predict future product sales using historical sales records, store information, promotional activities, holidays, and oil price trends.

The project demonstrates a complete machine learning workflow including data preprocessing, exploratory data analysis (EDA), feature engineering, model training, evaluation, prediction, and deployment using Streamlit.

---

# Business Problem

Retail businesses often struggle with inventory planning due to uncertain customer demand.

Incorrect demand estimation leads to:

- Overstocking
- Stock shortages
- Revenue loss
- Increased storage costs
- Poor customer satisfaction

This project helps businesses forecast product demand more accurately using machine learning.

---

# Project Objectives

- Clean and preprocess retail sales data
- Perform exploratory data analysis (EDA)
- Merge multiple datasets into one training dataset
- Engineer meaningful features
- Train multiple regression models
- Compare model performance
- Select the best-performing model
- Build an interactive Streamlit application for prediction
- Save trained model for future inference

---

# Dataset

The project uses five datasets.

| Dataset | Description |
|----------|-------------|
| train.csv | Historical sales data |
| transactions.csv | Daily store transactions |
| stores.csv | Store information |
| holidays_events.csv | Holiday calendar |
| oil.csv | Daily oil prices |

These datasets are merged into a single dataset before training.

---

# Project Structure

```text
Sales-Demand-Forecasting-System
│
├── app.py
├── README.md
├── requirements.txt
├── .gitignore
│
├── config/
│
├── data/
│   ├── train.csv
│   ├── train_cleaned.csv
│   ├── transactions.csv
│   ├── stores.csv
│   ├── holidays_events.csv
│   ├── oil.csv
│   ├── final_dataset.csv
│   └── feature_engineered.csv
│
├── docs/
│   └── technical_report.md
│
├── images/
│
├── models/
│   └── best_model.pkl
│
├── outputs/
│
├── predictions/
│   └── model_predictions.csv
│
└── src/
    ├── check_dataset.py
    ├── data_cleaning.py
    ├── eda.py
    ├── evaluate.py
    ├── feature_engineering.py
    ├── load_data.py
    ├── merge_data.py
    ├── predict.py
    ├── preprocessing.py
    ├── train_model.py
    └── utils.py
```

---

# Project Workflow

```
Raw Data

↓

Data Cleaning

↓

Exploratory Data Analysis (EDA)

↓

Merge Datasets

↓

Feature Engineering

↓

Train-Test Split

↓

Model Training

↓

Model Evaluation

↓

Best Model Selection

↓

Prediction

↓

Streamlit Dashboard
```

---

# Technologies Used

## Programming Language

- Python

## Libraries

- Pandas
- NumPy
- Scikit-learn
- XGBoost
- Streamlit
- Matplotlib
- Joblib

---

# Machine Learning Models

The following regression models were trained and compared.

### Linear Regression

- Simple baseline model.

### Random Forest Regressor

- Ensemble learning algorithm using multiple decision trees.

### XGBoost Regressor

- Gradient boosting model providing the best prediction performance.

---

# Feature Engineering

The following features were created.

- Year
- Month
- Day
- Day of Week
- Week of Year
- Store Cluster
- Transactions
- Oil Price
- Product Family Encoding
- Promotion Features

---

# Model Evaluation

The models were evaluated using

- Mean Absolute Error (MAE)
- Mean Squared Error (MSE)
- Root Mean Squared Error (RMSE)
- R² Score

---

# Model Performance

| Model | MAE | RMSE | R² Score |
|--------|-----|------|----------|
| Linear Regression | 7.61 | 8.90 | 0.8848 |
| Random Forest | 7.83 | 9.24 | 0.8759 |
| XGBoost | 7.51 | 8.71 | **0.8898** |

---

# Best Model

**XGBoost Regressor**

The trained model is saved as

```
models/best_model.pkl
```

---

# Streamlit Dashboard

The dashboard provides

- Dataset Preview
- Sales Prediction
- Model Loading
- Prediction Output
- Interactive User Interface

Run using

```bash
streamlit run app.py
```

---

# Installation

Clone the repository

```bash
git clone https://github.com/nikhilpatil-np/Sales-Demand-Forecasting-System.git
```

Move into the project

```bash
cd Sales-Demand-Forecasting-System
```

Create virtual environment

```bash
python -m venv .venv
```

Activate environment

### Windows

```bash
.venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run application

```bash
streamlit run app.py
```

---

# Future Improvements

- Add Prophet Forecasting
- Add ARIMA Forecasting
- Add LSTM Model
- Forecast Multiple Future Days
- Interactive Sales Charts
- Confidence Interval Visualization
- Model Explainability using SHAP
- Cloud Deployment

---

# Learning Outcomes

This project demonstrates

- Data Cleaning
- Exploratory Data Analysis
- Data Preprocessing
- Dataset Merging
- Feature Engineering
- Regression Models
- Model Evaluation
- Machine Learning Deployment
- Streamlit Development
- End-to-End ML Pipeline

---

# Author

**Nikhil Patil**

AI/ML Engineer Intern

Python | Machine Learning | Deep Learning | Generative AI | NLP | Streamlit | FastAPI | XGBoost | Scikit-learn

---

# License

This project is developed for educational and portfolio purposes.