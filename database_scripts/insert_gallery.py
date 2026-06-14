# insert_gallery.py

import sqlite3

conn = sqlite3.connect("csk.db")

cursor = conn.cursor()

gallery_data = [

("MS Dhoni", "dhoni.jpg", "Players"),

("IPL Trophy", "trophy.jpg", "Trophies"),

("Chepauk Stadium", "chepauk.jpg", "Stadium"),

("Championship Celebration", "celebration.jpg", "Celebrations"),

("Yellow Army", "fans.jpg", "Fans")

]

cursor.executemany("""
INSERT INTO gallery
(title,image,category)
VALUES(?,?,?)
""", gallery_data)

conn.commit()
conn.close()

print("Gallery Data Added!")