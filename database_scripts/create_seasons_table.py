# create_seasons_table.py

import sqlite3

conn = sqlite3.connect("csk.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS seasons(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    year INTEGER,
    position TEXT,
    captain TEXT,
    result TEXT
)
""")

conn.commit()
conn.close()

print("Seasons Table Created!")