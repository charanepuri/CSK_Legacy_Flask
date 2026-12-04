import os
import sqlite3

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "csk.db")

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

gallery_data = [
    ("MS Dhoni", "dhoni.jpg", "Players"),
    ("IPL Trophy", "trophy.jpg", "Trophies"),
    ("Chepauk Stadium", "chepauk.jpg", "Stadium"),
    ("Championship Celebration", "celebration.jpg", "Celebrations"),
    ("Yellow Army", "fans.jpg", "Fans"),
] + [
    (f"CSK Iconic Moment #{i}", f"gallery{i}.jpg", "Moments")
    for i in range(1, 21)
]

cursor.execute("DELETE FROM gallery")
cursor.execute("DELETE FROM sqlite_sequence WHERE name = 'gallery'")

cursor.executemany(
    """
    INSERT INTO gallery (title, image, category)
    VALUES (?, ?, ?)
    """,
    gallery_data,
)

conn.commit()
conn.close()

print("Gallery Data Added!")
