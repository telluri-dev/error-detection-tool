import sqlite3
from contextlib import contextmanager

DB_PATH = "error_analytics.db"

@contextmanager
def get_connection():
    conn = sqlite3.connect(DB_PATH)
    try:
        yield conn
    finally:
        conn.close()

def initialize_db():
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS error_events (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                log_level TEXT,
                original_message TEXT,
                file_source TEXT
            )
        """)
        conn.commit()

def batch_insert_events(events, batch_size=500):
    with get_connection() as conn:
        cursor = conn.cursor()
        query = """
            INSERT INTO error_events (log_level, original_message, file_source)
            VALUES (?, ?, ?)
        """
        
        batch = []
        for event in events:
            batch.append((event["level"], event["message"], event["source"]))
            if len(batch) >= batch_size:
                cursor.executemany(query, batch)
                conn.commit()
                batch = []
                
        if batch:
            cursor.executemany(query, batch)
            conn.commit()
