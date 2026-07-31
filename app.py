"""
Main Application
"""

from src.load_data import load_dataset
from src.preprocessing import clean_dataset


def main():

    print("=" * 70)

    print(" SALES & DEMAND FORECASTING SYSTEM ")

    print("=" * 70)

    dataset = load_dataset()

    if dataset is not None:

        dataset = clean_dataset(dataset)

        print("\nProject Setup Completed Successfully")


if __name__ == "__main__":

    main()