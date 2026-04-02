"""Core analysis logic for sales data."""

import pandas as pd


def load_sales_data(filepath: str) -> pd.DataFrame:
    """Load sales data from a CSV file.

    Args:
        filepath: Path to the CSV file

    Returns:
        DataFrame containing the sales data
    """
    return pd.read_csv(filepath)


def analyze_sales(df: pd.DataFrame) -> dict:
    """Calculate sales statistics.

    Args:
        df: DataFrame with 'sales' column

    Returns:
        Dictionary with row_count, total_sales, and average_sales
    """
    return {
        "row_count": len(df),
        "total_sales": df["sales"].sum(),
        "average_sales": df["sales"].mean(),
    }
