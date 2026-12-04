import os
import sqlite3
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
BASE_DIR = os.path.dirname(SCRIPT_DIR)
DB_PATH = os.path.join(BASE_DIR, "csk.db")

if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from squad_data import squads

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

cursor.execute("DELETE FROM squads")
cursor.execute("DELETE FROM sqlite_sequence WHERE name = 'squads'")

cursor.executemany(
    """
    INSERT INTO squads (year, player_name)
    VALUES (?, ?)
    """,
    squads,
)

conn.commit()
conn.close()

print("Squad Data Inserted Successfully!")
