"""
data_cleaning.py

This script loads a messy sales dataset and applies cleaning steps:
- standardizes column names
- strips whitespace
- handles missing values
- removes invalid negative values
The cleaned file is saved to data/processed/sales_data_clean.csv.
"""

import pandas as pd

# This function loads a CSV file from a given file path.
# (This is where you trigger Copilot)
def load_data(file_path: str):
    df = pd.read_csv(file_path)
    return df

# This function standardizes column names and returns a cleaned DataFrame.
# (This is where you trigger Copilot)
def clean_column_names(df):
    df.columns = (
        df.columns
        .str.lower()
        .str.strip()
        .str.replace(" ", "_")
    )
    return df

# This function fills missing numeric values with zeros.
def handle_missing_values(df):
    df["price"] = df["price"].fillna(0)
    df["quantity"] = df["quantity"].fillna(0)
    return df

# This function removes invalid rows with negative values.
def remove_invalid_rows(df):
    df = df[df["price"] >= 0]
    df = df[df["quantity"] >= 0]
    return df

if __name__ == "__main__":
    raw_path = "data/raw/sales_data_raw.csv"
    cleaned_path = "data/processed/sales_data_clean.csv"

    df_raw = load_data(raw_path)
    df_clean = clean_column_names(df_raw)
    df_clean = handle_missing_values(df_clean)
    df_clean = remove_invalid_rows(df_clean)

    df_clean.to_csv(cleaned_path, index=False)

    print("Cleaning complete. First few rows:")
    print(df_clean.head())