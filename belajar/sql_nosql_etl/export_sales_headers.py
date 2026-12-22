import mssql_python
import sqlite3
import os

import config
MSSQL_CONFIG = config.MSSQL_CONFIG

CONN_STR = (
    f"SERVER={MSSQL_CONFIG['server']},{MSSQL_CONFIG['port']};"
    f"DATABASE={MSSQL_CONFIG['database']};"
    f"UID={MSSQL_CONFIG['username']};"
    f"PWD={MSSQL_CONFIG['password']};"
    "TrustServerCertificate=yes;"
)

DATA_DIR = './data'
os.makedirs(DATA_DIR, exist_ok=True)

def export_to_sqlite(mssql_cur):
    db_path = os.path.join(DATA_DIR, 'data_retail.db')
    ## If you want to keep existing tables (like transformed_inventory), remove these two lines:
    # if os.path.exists(db_path):
    #     os.remove(db_path)
    sl_conn = sqlite3.connect(db_path)
    sl_cur = sl_conn.cursor()

    # Updated query for sales_headers
    query = """
        SELECT id, branch_id, customer_id, transaction_date, payment_method, total_amount 
        FROM sales_headers
    """
    try:
        rows = mssql_cur.execute(query, ()).fetchall()
        print(f'berhasil query mssql, jumlah rows: {len(rows)}')
    except Exception as e:
        print(f'error querying mssql: {e}')
        return

    # Updated schema for sales_headers
    sqlite_ensure_db = """
        CREATE TABLE IF NOT EXISTS sales_headers (
            id INT PRIMARY KEY, 
            branch_id INT, 
            customer_id INT, 
            transaction_date TEXT, 
            payment_method TEXT, 
            total_amount INT)
            """
    
    try:
        sl_cur.execute(sqlite_ensure_db)
        print(f'successfully ensured sqlite table exists')
    except Exception as e:
        print(f'error ensuring sqlitedb exist: {e}')
        return
    
    # Updated insert positional arguments
    sqlite_insert_query = """
        INSERT INTO sales_headers (
            id, 
            branch_id, 
            customer_id, 
            transaction_date, 
            payment_method, 
            total_amount)
        VALUES (?, ?, ?, ?, ?, ?)
        """
    try:
        sl_cur.executemany(sqlite_insert_query, rows)
        sl_conn.commit()
        print(f'successfully inserted {len(rows)} rows into sqlite')
    except Exception as e:
        print(f'error inserting into sqlite: {e}')
        return

if __name__ == '__main__':
    print('Pastikan container MSSQL sudah jalan:')
    conn = mssql_python.connect(CONN_STR, fast_executemany=True)
    cur = conn.cursor()

    export_to_sqlite(cur)