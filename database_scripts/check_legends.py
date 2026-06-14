# check_legends.py

import sqlite3

conn = sqlite3.connect("csk.db")
cursor = conn.cursor()

cursor.execute("""
SELECT name, image
FROM legends
""")

rows = cursor.fetchall()

for row in rows:
    print(row)

conn.close()