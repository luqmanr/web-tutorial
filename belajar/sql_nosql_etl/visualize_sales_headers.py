import os
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Define paths matching your ETL script
DATA_DIR = './data'
DB_PATH = os.path.join(DATA_DIR, 'data_retail.db')

def visualize_daily_payments():
    # Verify database existence before pulling data
    if not os.path.exists(DB_PATH):
        print(f"Error: Database not found at {DB_PATH}. Please run the ETL script first.")
        return

    # 1. Fetch sales header details from SQLite
    print("Reading data from SQLite database...")
    conn = sqlite3.connect(DB_PATH)
    query = """
        SELECT transaction_date, payment_method, total_amount 
        FROM sales_headers
    """
    df = pd.read_sql(query, conn)
    conn.close()

    if df.empty:
        print("No data available to visualize.")
        return

    # 2. Preprocess dates
    # Parsing as datetime, then formatting back to standard YYYY-MM-DD string formats.
    # Grouping by a string representation of dates avoids Matplotlib's complex internal
    # datetime-axis-formatter, preventing "Must supply freq for datetime value" errors.
    df['transaction_date_str'] = pd.to_datetime(df['transaction_date']).dt.strftime('%Y-%m-%d')
    
    # Pivot to aggregate total daily transactions (size count) by payment method
    daily_pivot = df.groupby(['transaction_date_str', 'payment_method']).size().unstack(fill_value=0)
    daily_pivot = daily_pivot.sort_index()

    # 3. Build the Visualization (Matplotlib & Seaborn)
    print("Generating stacked bar chart...")
    sns.set_style("whitegrid")
    fig, ax = plt.subplots(figsize=(12, 6))

    x_labels = daily_pivot.index.tolist()
    bottom = None

    # Iteratively stack each payment method series manually to stay safe from pandas plotting bugs
    for method in daily_pivot.columns:
        heights = daily_pivot[method].values
        if bottom is None:
            ax.bar(x_labels, heights, label=method)
            bottom = heights.copy()
        else:
            ax.bar(x_labels, heights, bottom=bottom, label=method)
            bottom += heights

    # Add descriptive titles and label properties
    ax.set_title('Daily Transaction Count by Payment Method', fontsize=14, fontweight='bold', pad=15)
    ax.set_xlabel('Transaction Date', fontsize=11, labelpad=10)
    ax.set_ylabel('Number of Transactions', fontsize=11)
    
    # Rotate the date labels for clean alignment
    plt.xticks(rotation=45, ha='right')
    
    # Place the legend neatly outside the plotting viewport
    ax.legend(title='Payment Method', bbox_to_anchor=(1.05, 1), loc='upper left')
    plt.tight_layout()

    # 4. Save and export the chart output
    output_image = os.path.join(DATA_DIR, 'daily_payment_methods.png')
    plt.savefig(output_image, dpi=300)
    print(f"Success! Visualization saved to: {output_image}")
    plt.show()

if __name__ == '__main__':
    visualize_daily_payments()