import sqlite3
from pathlib import Path
from datetime import datetime

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "database" / "sentinel.db"


def get_connection():
    return sqlite3.connect(DB_PATH)


def initialize_database():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS crisis_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            supplier_id TEXT,
            crisis_type TEXT,
            severity TEXT,
            risk_score REAL,
            alternative_supplier TEXT,
            recovery_status TEXT,
            event_time TEXT
        )
    """)

    connection.commit()
    connection.close()


def save_crisis(
    supplier_id,
    crisis_type,
    severity,
    risk_score,
    alternative_supplier,
    recovery_status
):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO crisis_history (
            supplier_id,
            crisis_type,
            severity,
            risk_score,
            alternative_supplier,
            recovery_status,
            event_time
        )
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        supplier_id,
        crisis_type,
        severity,
        risk_score,
        alternative_supplier,
        recovery_status,
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))

    connection.commit()
    connection.close()


def get_crisis_history():

    connection = get_connection()

    import pandas as pd

    history = pd.read_sql_query(
        "SELECT * FROM crisis_history ORDER BY id DESC",
        connection
    )

    connection.close()

    return history