import sqlite3

conn = sqlite3.connect("csk.db")
cursor = conn.cursor()

cursor.execute("""
UPDATE legends
SET image='dhoni_img.jpg'
WHERE name='MS Dhoni'
""")

cursor.execute("""
UPDATE legends
SET image='sureshraine_img.jpg'
WHERE name='Suresh Raina'
""")

cursor.execute("""
UPDATE legends
SET image='ravindrajadeja_img.jpg'
WHERE name='Ravindra Jadeja'
""")

conn.commit()
conn.close()

print("Legend image paths updated!")