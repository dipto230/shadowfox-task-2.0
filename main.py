from scripts.data_cleaning import load_data, basic_cleaning
from scripts.analysis import summary_metrics, load_clean
from scripts.visualization import plot_sales_vs_profit, plot_monthly_sales, plot_top_products

def run_pipeline():
    # 1. Load and clean
    df = load_data()
    dfc = basic_cleaning(df)
    out = 'data/superstore_cleaned.csv'
    dfc.to_csv(out, index=False)
    print('Saved cleaned:', out)

    # 2. Metrics
    dfc = load_clean()
    metrics = summary_metrics(dfc)
    print('Summary metrics:')
    for k, v in metrics.items():
        print(f' {k}: {v}')

    # 3. Visualizations
    plot_sales_vs_profit(dfc)
    plot_monthly_sales(dfc)
    plot_top_products(dfc, n=10)


if __name__ == '__main__':
    run_pipeline()
