import os
import sqlite3

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "csk.db")

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

cursor.execute("DELETE FROM squads")
cursor.execute("DELETE FROM sqlite_sequence WHERE name = 'squads'")

conn.commit()
conn.close()

print("Squads Table Cleared!")
