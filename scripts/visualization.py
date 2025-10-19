import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from pathlib import Path

OUTPUT_DIR = Path(__file__).resolve().parents[1] / 'output'
OUTPUT_DIR.mkdir(exist_ok=True)  # Create folder if missing


def plot_sales_vs_profit(df: pd.DataFrame, save: bool = True):
    plt.figure(figsize=(9, 6))
    sns.scatterplot(
        x='Sales',
        y='Profit',
        hue='Category' if 'Category' in df.columns else None,
        alpha=0.7,
        data=df  # ✅ Add this to fix ValueError
    )
    plt.title('Sales vs Profit')
    if save:
        p = OUTPUT_DIR / 'sales_vs_profit.png'
        plt.savefig(p, bbox_inches='tight')
        print('Saved:', p)
    plt.show()


def plot_monthly_sales(df: pd.DataFrame, save: bool = True):
    if 'Order_Month' not in df.columns and 'Order_Date' in df.columns:
        df['Order_Month'] = pd.to_datetime(df['Order_Date']).dt.to_period('M')

    monthly = df.groupby('Order_Month')['Sales'].sum()
    plt.figure(figsize=(10, 5))
    sns.lineplot(
        x=monthly.index.astype(str),
        y=monthly.values,
        marker='o'
    )
    plt.title('Monthly Sales')
    plt.xlabel('Month')
    plt.ylabel('Sales')
    if save:
        p = OUTPUT_DIR / 'monthly_sales.png'
        plt.savefig(p, bbox_inches='tight')
        print('Saved:', p)
    plt.show()


def plot_top_products(df: pd.DataFrame, n=10, save: bool = True):
    if 'Product_Name' in df.columns:
        top = df.groupby('Product_Name')['Sales'].sum().nlargest(n).reset_index()
        plt.figure(figsize=(12, 6))
        sns.barplot(
            x='Product_Name',
            y='Sales',
            data=top,
            palette='viridis'
        )
        plt.title(f'Top {n} Products by Sales')
        plt.xticks(rotation=45, ha='right')
        plt.ylabel('Sales')
        if save:
            p = OUTPUT_DIR / f'top_{n}_products.png'
            plt.savefig(p, bbox_inches='tight')
            print('Saved:', p)
        plt.show()


if __name__ == '__main__':
    from scripts.analysis import load_clean
    df = load_clean()
    plot_sales_vs_profit(df)
    plot_monthly_sales(df)
    plot_top_products(df, 10)
