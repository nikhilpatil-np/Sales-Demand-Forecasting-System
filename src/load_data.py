"""
Load Dataset Module
"""

import pandas as pd
from config.config import DATA_PATH


def load_dataset():

    try:

        df = pd.read_csv(DATA_PATH)

        print("=" * 60)
        print("Dataset Loaded Successfully")
        print("=" * 60)

        return df

    except Exception as e:

        print("Error :", e)

        return None


if __name__ == "__main__":

    data = load_dataset()

    if data is not None:

        print(data.head())