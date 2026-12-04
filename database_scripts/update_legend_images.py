import os
import sqlite3

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "csk.db")

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

cursor.execute(
    "UPDATE legends SET image = 'dhoni_img.jpg' WHERE name = 'MS Dhoni'"
)
cursor.execute(
    "UPDATE legends SET image = 'sureshraina_img.jpg' WHERE name = 'Suresh Raina'"
)
cursor.execute(
    "UPDATE legends SET image = 'ravindrajadeja_img.jpg' WHERE name = 'Ravindra Jadeja'"
)

conn.commit()
conn.close()

print("Legend image paths updated!")
