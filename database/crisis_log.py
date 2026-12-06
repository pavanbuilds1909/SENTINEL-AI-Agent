import sqlite3
import pandas as pd
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATABASE_FILE = BASE_DIR / "database" / "sentinel.db"


# Initialize database
def initialize_database():

    connection = sqlite3.connect(DATABASE_FILE)

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS crisis_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            supplier_id TEXT,
            crisis_type TEXT,
            severity TEXT,
            risk_score INTEGER,
            alternative_supplier TEXT,
            recovery_status TEXT,
            event_time TEXT
        )
    """)

    connection.commit()
    connection.close()


# Record a new crisis
def log_crisis(
    supplier_id,
    crisis_type,
    severity,
    risk_score,
    alternative_supplier,
    recovery_status
):

    connection = sqlite3.connect(DATABASE_FILE)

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

    record_id = cursor.lastrowid

    connection.close()

    return record_id


# Update recovery status
def update_recovery_status(crisis_id, recovery_status):

    if crisis_id is None:
        return

    connection = sqlite3.connect(DATABASE_FILE)

    connection.execute("""
        UPDATE crisis_history
        SET recovery_status = ?
        WHERE id = ?
    """, (recovery_status, crisis_id))

    connection.commit()
    connection.close()


# Retrieve crisis history
def get_crisis_history():

    connection = sqlite3.connect(DATABASE_FILE)

    history = connection.execute("""
        SELECT * FROM crisis_history
        ORDER BY id DESC
    """).fetchall()

    connection.close()

    columns = [
        "ID",
        "Supplier ID",
        "Crisis Type",
        "Severity",
        "Risk Score",
        "Alternative Supplier",
        "Recovery Status",
        "Event Time"
    ]

    return pd.DataFrame(history, columns=columns)