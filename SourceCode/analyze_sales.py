"""Descriptive analysis for the synthetic retail sales demo dataset.
Run from the project root with: python SourceCode/analyze_sales.py
Requires pandas: python -m pip install pandas
"""
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_FILE = PROJECT_ROOT / "Dataset" / "Retail_Sales_Cleaned.csv"


def main() -> None:
    df = pd.read_csv(DATA_FILE, parse_dates=["Order Date", "Ship Date"])
    sales = df["Sales"].sum()
    profit = df["Profit"].sum()
    print("SYNTHETIC RETAIL SALES DEMO — NOT COMPANY DATA")
    print(f"Rows: {len(df):,}")
    print(f"Distinct orders: {df['Order ID'].nunique():,}")
    print(f"Total sales (USD): ${sales:,.2f}")
    print(f"Total profit (USD): ${profit:,.2f}")
    print(f"Profit margin: {profit / sales:.2%}" if sales else "Profit margin: n/a")
    print("\nSales by region:")
    print(df.groupby("Region")["Sales"].sum().sort_values(ascending=False).to_string())
    print("\nProfit by category:")
    print(df.groupby("Category")["Profit"].sum().sort_values(ascending=False).to_string())


if __name__ == "__main__":
    main()
