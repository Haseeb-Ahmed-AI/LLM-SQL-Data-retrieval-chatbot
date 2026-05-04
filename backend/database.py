import sqlite3
import os
from pathlib import Path

DB_PATH = Path(__file__).parent / "patients.db"

def get_connection():
    """Get a connection to the SQLite database."""
    conn = sqlite3.connect(str(DB_PATH))
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Initialize the database with the patients table."""
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS patients (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER NOT NULL,
            gender TEXT NOT NULL,
            city TEXT NOT NULL,
            smoker INTEGER NOT NULL,
            employment_status TEXT NOT NULL,
            bmi REAL NOT NULL,
            diabetes INTEGER NOT NULL,
            hypertension INTEGER NOT NULL,
            heart_disease INTEGER NOT NULL,
            income_usd INTEGER NOT NULL,
            education TEXT NOT NULL,
            marital_status TEXT NOT NULL
        )
    """)
    
    conn.commit()
    conn.close()

def run_query(sql: str):
    """
    Execute a SQL query and return results.
    Returns: (columns, rows, error_msg)
    """
    try:
        conn = get_connection()
        cursor = conn.cursor()
        
        # Execute the query
        cursor.execute(sql)
        
        # Fetch results
        rows = cursor.fetchall()
        columns = [description[0] for description in cursor.description] if cursor.description else []
        
        # Convert rows to list of lists
        rows_list = [list(row) for row in rows]
        
        conn.close()
        
        return columns, rows_list, None
    except Exception as e:
        return [], [], str(e)

def get_total_count():
    """Get total number of patients in the database."""
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM patients")
        count = cursor.fetchone()[0]
        conn.close()
        return count
    except:
        return 0
