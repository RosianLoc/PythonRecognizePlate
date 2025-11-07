import sqlite3
import os

class PlateDatabase:
    def __init__(self, db_path):
        os.makedirs(os.path.dirname(db_path), exist_ok=True)
        self.conn = sqlite3.connect(db_path)
        self.cursor = self.conn.cursor()
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS plates(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                plate TEXT,
                timestamp TEXT
            )
        """)
        self.conn.commit()

    def insert_plate(self, plate):
        self.cursor.execute(
            "INSERT INTO plates (plate, timestamp) VALUES (?, datetime('now'))", (plate,)
        )
        self.conn.commit()

    def close(self):
        self.conn.close()
