# create_matches_table.py

import sqlite3

conn = sqlite3.connect("csk.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS matches(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    year INTEGER,
    opponent TEXT,
    venue TEXT,
    result TEXT,
    highlight TEXT
)
""")

conn.commit()
conn.close()

print("Matches Table Created!")