# create_squads_table.py

import sqlite3

conn = sqlite3.connect("csk.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS squads(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    year INTEGER NOT NULL,
    player_name TEXT NOT NULL
)
""")

conn.commit()
conn.close()

print("Squads Table Created!")