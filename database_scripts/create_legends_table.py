# create_legends_table.py

import sqlite3

conn = sqlite3.connect("csk.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS legends (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    name TEXT NOT NULL,

    role TEXT NOT NULL,

    years TEXT NOT NULL,

    image TEXT NOT NULL,

    description TEXT NOT NULL

)
""")

conn.commit()
conn.close()

print("Legends Table Created Successfully!")