import os
import sqlite3

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "csk.db")

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

seasons = [
    (2008, "2nd", "MS Dhoni", "Runners-up"),
    (2009, "4th", "MS Dhoni", "Semi-finalists"),
    (2010, "1st", "MS Dhoni", "Champions"),
    (2011, "1st", "MS Dhoni", "Champions"),
    (2012, "2nd", "MS Dhoni", "Runners-up"),
    (2013, "2nd", "MS Dhoni", "Runners-up"),
    (2014, "3rd", "MS Dhoni", "Playoffs"),
    (2015, "2nd", "MS Dhoni", "Runners-up"),
    (2016, "-", "-", "Suspended"),
    (2017, "-", "-", "Suspended"),
    (2018, "1st", "MS Dhoni", "Champions"),
    (2019, "2nd", "MS Dhoni", "Runners-up"),
    (2020, "7th", "MS Dhoni", "League Stage"),
    (2021, "1st", "MS Dhoni", "Champions"),
    (2022, "9th", "Ravindra Jadeja / MS Dhoni", "League Stage"),
    (2023, "1st", "MS Dhoni", "Champions"),
    (2024, "5th", "Ruturaj Gaikwad", "League Stage"),
    (2025, "10th", "Ruturaj Gaikwad / MS Dhoni", "League Stage"),
    (2026, "-", "Ruturaj Gaikwad", "League Stage"),
]

cursor.execute("DELETE FROM seasons")
cursor.execute("DELETE FROM sqlite_sequence WHERE name = 'seasons'")

cursor.executemany(
    """
    INSERT INTO seasons (year, position, captain, result)
    VALUES (?, ?, ?, ?)
    """,
    seasons,
)

conn.commit()
conn.close()

print("Seasons Added!")
