import os
import sqlite3

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "csk.db")

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS matches (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    year INTEGER NOT NULL,
    opponent TEXT NOT NULL,
    venue TEXT NOT NULL,
    result TEXT NOT NULL,
    highlight TEXT NOT NULL
)
""")

conn.commit()
conn.close()

print("Matches Table Created!")
