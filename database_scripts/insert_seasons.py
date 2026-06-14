# insert_seasons.py

import sqlite3

conn = sqlite3.connect("csk.db")

cursor = conn.cursor()

seasons = [
(2008,"2nd","MS Dhoni","Runners-up"),
(2009,"4th","MS Dhoni","Semi-finalists"),
(2010,"1st","MS Dhoni","Champions"),
(2011,"1st","MS Dhoni","Champions"),
(2012,"2nd","MS Dhoni","Runners-up"),
(2013,"2nd","MS Dhoni","Runners-up"),
(2014,"3rd","MS Dhoni","Playoffs"),
(2015,"2nd","MS Dhoni","Runners-up"),
(2016,"-","-","Suspended"),
(2017,"-","-","Suspended"),
(2018,"1st","MS Dhoni","Champions"),
(2019,"2nd","MS Dhoni","Runners-up"),
(2020,"7th","MS Dhoni","League Stage"),
(2021,"1st","MS Dhoni","Champions"),
(2022,"9th","MS Dhoni / Ravindra Jadeja","League Stage"),
(2023,"1st","MS Dhoni","Champions"),
(2024,"5th","Ruturaj Gaikwad","League Stage"),
(2025,"10th","Ruturaj Gaikwad / MS Dhoni","League Stage")
]

cursor.executemany("""
INSERT INTO seasons
(year, position, captain, result)
VALUES (?, ?, ?, ?)
""", seasons)

conn.commit()
conn.close()

print("Seasons Added!")