import sqlite3
from squad_data import squads

conn = sqlite3.connect("csk.db")

cursor = conn.cursor()

cursor.executemany("""
INSERT INTO squads(year, player_name)
VALUES (?, ?)
""", squads)

conn.commit()
conn.close()

print("Squad Data Inserted Successfully!")