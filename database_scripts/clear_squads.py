# clear_squads.py

import sqlite3

conn = sqlite3.connect("csk.db")

cursor = conn.cursor()

cursor.execute("DELETE FROM squads")

conn.commit()

conn.close()

print("Squads Table Cleared!")