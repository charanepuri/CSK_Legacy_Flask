# clear_legends.py

import sqlite3

conn = sqlite3.connect("csk.db")
cursor = conn.cursor()

cursor.execute("DELETE FROM legends")

conn.commit()
conn.close()

print("Legends Cleared!")