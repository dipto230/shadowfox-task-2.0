import pandas as pd
from pathlib import Path

DATA_PATH = Path(__file__).resolve().parents[1] / 'data' / 'Sample - Superstore.csv'


def load_data(path: Path = DATA_PATH) -> pd.DataFrame:
    # Use ISO-8859-1 encoding to handle non-UTF8 characters
    df = pd.read_csv(path, encoding='ISO-8859-1', low_memory=False)
    return df


def basic_cleaning(df: pd.DataFrame) -> pd.DataFrame:
    # Standardize column names
    df.columns = [c.strip().replace(' ', '_') for c in df.columns]

    # Parse dates
    for col in ['Order_Date', 'Ship_Date', 'Order Date', 'Ship Date']:
        if col in df.columns:
            try:
                df[col] = pd.to_datetime(df[col], errors='coerce')
            except Exception:
                pass

    # Drop duplicates
    df = df.drop_duplicates()

    # Trim string columns and remove non-breaking spaces
    obj_cols = df.select_dtypes(include='object').columns
    for c in obj_cols:
        df[c] = df[c].str.replace('\xa0', ' ').str.strip()

    # Numeric coercion
    if 'Sales' in df.columns:
        df['Sales'] = pd.to_numeric(df['Sales'], errors='coerce')
    if 'Profit' in df.columns:
        df['Profit'] = pd.to_numeric(df['Profit'], errors='coerce')
    if 'Discount' in df.columns:
        df['Discount'] = pd.to_numeric(df['Discount'], errors='coerce')

    # Drop rows missing Sales or Profit
    df = df.dropna(subset=[c for c in ['Sales', 'Profit'] if c in df.columns])

    # Derived fields
    if 'Order_Date' in df.columns:
        df['Order_Month'] = df['Order_Date'].dt.to_period('M')
        df['Order_Year'] = df['Order_Date'].dt.year

    # Calculate Profit Margin
    if 'Sales' in df.columns and 'Profit' in df.columns:
        df['Profit_Margin'] = df.apply(
            lambda row: row['Profit'] / row['Sales'] if row['Sales'] != 0 else 0,
            axis=1
        )

    return df
