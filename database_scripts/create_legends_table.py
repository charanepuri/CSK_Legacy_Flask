import os
import sqlite3

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "csk.db")

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS legends (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    role TEXT NOT NULL,
    years TEXT NOT NULL,
    image TEXT NOT NULL,
    achievement TEXT NOT NULL DEFAULT '',
    description TEXT NOT NULL DEFAULT ''
)
""")

existing_cols = {
    row[1] for row in cursor.execute("PRAGMA table_info(legends)").fetchall()
}
if "achievement" not in existing_cols:
    cursor.execute("ALTER TABLE legends ADD COLUMN achievement TEXT NOT NULL DEFAULT ''")
if "description" not in existing_cols:
    cursor.execute("ALTER TABLE legends ADD COLUMN description TEXT NOT NULL DEFAULT ''")

conn.commit()
conn.close()

print("Legends Table Created Successfully!")
