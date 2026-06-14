# create_gallery_table.py

import sqlite3

conn = sqlite3.connect("csk.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS gallery(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    image TEXT,
    category TEXT
)
""")

conn.commit()
conn.close()

print("Gallery Table Created!")