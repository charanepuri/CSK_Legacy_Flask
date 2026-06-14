# check_squads.py

import sqlite3

conn = sqlite3.connect("csk.db")

cursor = conn.cursor()

cursor.execute("SELECT * FROM squads")

rows = cursor.fetchall()

for row in rows:
    print(row)

conn.close()