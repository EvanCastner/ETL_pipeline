import sqlite3
import pandas as pd

DB_PATH = 'data/output/experiments.db'

def connect():
    return sqlite3.connect(DB_PATH)

def get_summary():
    conn = connect()
    df = pd.read_sql("SELECT * FROM experiments LIMIT 10", conn)
    conn.close()
    return df

def get_all():
    conn = connect()
    df = pd.read_sql("SELECT * FROM experiments", conn)
    conn.close()
    return df

def get_source_summary():
    conn = connect()
    df = pd.read_sql("""
        SELECT source_file, source_sheet, COUNT(*) as row_count
        FROM experiments
        GROUP BY source_file, source_sheet
        """, conn)
    conn.close()
    return df

def query_by_value(column, value):
    conn = connect()
    df = pd.read_sql("SELECT * FROM experiments LIMIT 0", conn)
    if column not in df.columns:
        conn.close()
        print(f"Column '{column}' does not exist in the database")
        return None
    df = pd.read_sql(f"SELECT * FROM experiments WHERE {column} = ?", conn, params=(value,))
    conn.close()
    return df

if __name__ == "__main__":
    print("--- Sample Data ---")
    print(get_summary())
    print("\n--- Source Summary ---")
    print(get_source_summary())
    print("\n--- By Value ---")
    print(query_by_value('segment', 'Government'))