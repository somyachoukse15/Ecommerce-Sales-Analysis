"""
E-commerce Sales Data Analysis
A beginner-friendly project using Pandas, NumPy, and Matplotlib.
"""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


# Project paths
DATA_FILE = Path("data") / "sales.csv"


def load_data():
    """Load the sales dataset from the data folder."""
    if not DATA_FILE.exists():
        print(f"Dataset not found: {DATA_FILE}")
        print("We will add the sales dataset in the next project step.")
        return None

    return pd.read_csv(DATA_FILE)


def main():
    """Run the initial project checks."""
    print("=" * 45)
    print("       E-COMMERCE SALES ANALYSIS")
    print("=" * 45)

    print("\nLibraries imported successfully:")
    print(f"Pandas: {pd.__version__}")
    print(f"NumPy: {np.__version__}")
    print(f"Matplotlib: {plt.matplotlib.__version__}")

    sales_data = load_data()

    if sales_data is not None:
        print("\nDataset loaded successfully!")
        print(f"Rows: {sales_data.shape[0]}")
        print(f"Columns: {sales_data.shape[1]}")
        print("\nFirst five rows:")
        print(sales_data.head())


if __name__ == "__main__":
    main()
