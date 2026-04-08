import sqlite3

def load_to_sqlite(df, db_name="sales.db", table_name="sales_data"):
    """Load DataFrame into SQLite database."""
    try:
        conn = sqlite3.connect(db_name)
        df.to_sql(table_name, conn, if_exists="replace", index=False)
        conn.close()
        print(f"Data loaded successfully into {table_name}.")
    except Exception as e:
        print("Error during loading:", e)
