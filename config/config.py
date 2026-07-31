"""
Project Configuration File
Author : Nikhil Patil
Project : Sales & Demand Forecasting System
"""

import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATA_PATH = os.path.join(BASE_DIR, "data", "sales_data.csv")

MODEL_PATH = os.path.join(BASE_DIR, "models")

OUTPUT_PATH = os.path.join(BASE_DIR, "outputs")