import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ==========================================
# 1. SETUP DUMMY DATABASE (For demonstration)
# ==========================================
conn = sqlite3.connect('./data/data_retail.db') # Creates a temporary database in RAM
cursor = conn.cursor()

# Create the table based on your schema
cursor.execute('''
CREATE TABLE IF NOT EXISTS transformed_inventory(
    id INT PRIMARY KEY, 
    product_name TEXT,
    branch_id INT, 
    branch_name TEXT, 
    product_id INT, 
    product_category TEXT, 
    stock_qty INT, 
    last_updated DATETIME
)
''')

# ==========================================
# 2. QUERY THE DATA (Optimized for Top 10 Products)
# ==========================================
query = '''
    WITH TopProducts AS (
        -- First, find the top 10 products by total overall stock
        SELECT product_name
        FROM transformed_inventory
        GROUP BY product_name
        ORDER BY SUM(stock_qty) DESC
        LIMIT 10
    )
    -- Then, get the branch breakdown ONLY for those top 10 products
    SELECT 
        ti.product_name, 
        ti.branch_name, 
        SUM(ti.stock_qty) as total_stock
    FROM transformed_inventory ti
    JOIN TopProducts tp ON ti.product_name = tp.product_name
    GROUP BY ti.product_name, ti.branch_name
    ORDER BY ti.product_name, total_stock DESC;
'''

df = pd.read_sql_query(query, conn)

# ==========================================
# 3. VISUALIZE THE DATA (Stacked Bar Chart)
# ==========================================

# Pivot the data: Products become rows (index), Branches become columns
df_pivot = df.pivot(index='product_name', columns='branch_name', values='total_stock')

# Fill any missing combinations with 0 (e.g., if a product isn't in a specific branch)
df_pivot = df_pivot.fillna(0)

# Sort the products by their total stock (highest at the top of the chart)
df_pivot['_total'] = df_pivot.sum(axis=1)
df_pivot = df_pivot.sort_values('_total', ascending=True).drop(columns='_total')

# Create the stacked horizontal bar chart
ax = df_pivot.plot(
    kind='barh', 
    stacked=False,          # <-- This is what splits the bar by branch
    colormap='tab20',      # A colormap with distinct colors for branches
    figsize=(12, 7),
    edgecolor='white'      # Adds a white line between segments for readability
)

# Add labels and title
plt.title('Top 10 Products with Most Stock (Split by Branch)', fontsize=16, pad=15)
plt.xlabel('Total Stock Quantity', fontsize=12)
plt.ylabel('Product Name', fontsize=12)

# Move the legend (branch names) outside the plot so it doesn't cover the bars
plt.legend(
    title='Branch Name', 
    bbox_to_anchor=(1.05, 1), 
    loc='upper left',
    frameon=False
)

# Improve layout to prevent label cutoff
plt.tight_layout()
plt.show()

# Close the database connection
conn.close()