"""
Data Cleaning Module
"""

import pandas as pd


def clean_dataset(df):

    print("\nChecking Missing Values\n")

    print(df.isnull().sum())

    print("\nChecking Duplicate Records")

    print(df.duplicated().sum())

    df = df.drop_duplicates()

    print("\nDataset Shape :", df.shape)

    print("\nData Types\n")

    print(df.dtypes)

    return df