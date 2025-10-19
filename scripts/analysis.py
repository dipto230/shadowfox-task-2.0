import pandas as pd
from pathlib import Path

DATA_CLEAN = Path(__file__).resolve().parents[1] / 'data' / 'superstore_cleaned.csv'


def load_clean(path: Path = DATA_CLEAN) -> pd.DataFrame:
    return pd.read_csv(path, parse_dates=['Order_Date'], low_memory=False)


def summary_metrics(df: pd.DataFrame) -> dict:
    total_sales = df['Sales'].sum()
    total_profit = df['Profit'].sum()
    avg_profit_margin = (df['Profit_Margin'].dropna() * 100).mean()
    orders = df.shape[0]

    return {
        'total_sales': float(total_sales),
        'total_profit': float(total_profit),
        'avg_profit_margin_pct': float(avg_profit_margin),
        'total_orders': int(orders)
    }


def top_n_by_sales(df: pd.DataFrame, n=10) -> pd.DataFrame:
    if 'Product_Name' in df.columns:
        return df.groupby('Product_Name')['Sales'].sum().nlargest(n).reset_index()
    return df.groupby('Row_ID')['Sales'].sum().nlargest(n).reset_index()


def sales_by_category(df: pd.DataFrame) -> pd.DataFrame:
    if 'Category' in df.columns:
        return df.groupby(['Category'])[['Sales', 'Profit']].sum().reset_index()
    return pd.DataFrame()


if __name__ == '__main__':
    df = load_clean()
    print('Metrics:', summary_metrics(df))
    print('\nTop products by sales:\n', top_n_by_sales(df, 10))
