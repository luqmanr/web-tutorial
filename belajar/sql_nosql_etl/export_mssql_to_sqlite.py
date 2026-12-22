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

def map_mssql_to_sqlite_type(mssql_type):
    """Maps common MSSQL data types to affinity types in SQLite."""
    mssql_type = mssql_type.lower()
    if mssql_type in ['int', 'bigint', 'smallint', 'tinyint', 'bit']:
        return 'INTEGER'
    elif mssql_type in ['float', 'decimal', 'numeric', 'real', 'money', 'smallmoney']:
        return 'REAL'
    elif mssql_type in ['binary', 'varbinary', 'image']:
        return 'BLOB'
    else:
        return 'TEXT'  # Default fallback for varchar, nvarchar, datetime, uniqueidentifier, etc.

def dump_all_tables_to_sqlite(mssql_conn):
    db_path = os.path.join(DATA_DIR, 'data_retail.db')
    
    # Optional: Remove the existing SQLite file to ensure a clean full dump
    if os.path.exists(db_path):
        os.remove(db_path)
        print("Removed existing SQLite database for a fresh full dump.")

    sl_conn = sqlite3.connect(db_path)
    sl_cur = sl_conn.cursor()
    mssql_cur = mssql_conn.cursor()

    # Step 1: Query MSSQL to get all user-defined base tables
    try:
        mssql_cur.execute("""
            SELECT TABLE_NAME 
            FROM INFORMATION_SCHEMA.TABLES 
            WHERE TABLE_TYPE = 'BASE TABLE' AND TABLE_CATALOG = ?
        """, (MSSQL_CONFIG['database'],))
        tables = [row[0] for row in mssql_cur.fetchall()]
        print(f"Found {len(tables)} tables to dump: {tables}\n")
    except Exception as e:
        print(f"Error fetching table list from MSSQL: {e}")
        return

    # Step 2: Iterate through each table and replicate it in SQLite
    for table_name in tables:
        print(f"Processing table: {table_name}")
        
        # Fetch column names and data types for the current table
        try:
            mssql_cur.execute("""
                SELECT COLUMN_NAME, DATA_TYPE 
                FROM INFORMATION_SCHEMA.COLUMNS 
                WHERE TABLE_NAME = ? AND TABLE_CATALOG = ?
                ORDER BY ORDINAL_POSITION
            """, (table_name, MSSQL_CONFIG['database']))
            columns_info = mssql_cur.fetchall()
        except Exception as e:
            print(f"  -> Error fetching schema for {table_name}: {e}")
            continue

        # Build dynamic CREATE TABLE statement with type mapping
        col_definitions = []
        col_names = []
        for col_name, data_type in columns_info:
            sqlite_type = map_mssql_to_sqlite_type(data_type)
            # Brackets [] are used to escape potential reserved SQL keywords
            col_definitions.append(f"[{col_name}] {sqlite_type}")
            col_names.append(f"[{col_name}]")

        create_table_sql = f"CREATE TABLE IF NOT EXISTS [{table_name}] ({', '.join(col_definitions)});"
        
        try:
            sl_cur.execute(create_table_sql)
        except Exception as e:
            print(f"  -> Error creating table [{table_name}] in SQLite: {e}")
            continue

        # Step 3: Fetch all data from the MSSQL table
        try:
            mssql_cur.execute(f"SELECT * FROM [{table_name}]")
            rows = mssql_cur.fetchall()
            print(f"  -> Fetched {len(rows)} rows from MSSQL.")
        except Exception as e:
            print(f"  -> Error reading rows from MSSQL table [{table_name}]: {e}")
            continue

        if not rows:
            print(f"  -> Table [{table_name}] is empty. Schema created, skipping data insertion.")
            continue

        # Step 4: Batch insert data into the SQLite table
        placeholders = ", ".join(["?"] * len(col_names))
        insert_sql = f"INSERT INTO [{table_name}] ({', '.join(col_names)}) VALUES ({placeholders})"
        
        try:
            sl_cur.executemany(insert_sql, rows)
            sl_conn.commit()
            print(f"  -> Successfully dumped {len(rows)} rows into SQLite table [{table_name}].")
        except Exception as e:
            print(f"  -> Error inserting data into SQLite table [{table_name}]: {e}")
            sl_conn.rollback()

    # Clean up connections
    sl_conn.close()
    print("\nAll database tables have been successfully cloned to SQLite.")

if __name__ == '__main__':
    print('Pastikan container MSSQL sudah jalan:')
    conn = mssql_python.connect(CONN_STR, fast_executemany=True)
    
    dump_all_tables_to_sqlite(conn)
    conn.close()