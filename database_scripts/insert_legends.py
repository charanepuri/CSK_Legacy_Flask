import sqlite3

conn = sqlite3.connect("csk.db")

cursor = conn.cursor()

legends = [

(
    "MS Dhoni",
    "Captain • Wicket Keeper",
    "2008 - Present",
    "5 IPL Titles, Legend, Face Of CSK",
    "dhoni_img.jpg"
),

(
    "Suresh Raina",
    "Batter",
    "2008 - 2021",
    "Mr. IPL",
    "sureshraine_img.jpg"
),

(
    "Ravindra Jadeja",
    "All Rounder",
    "2012 - Present",
    "2023 Final Hero",
    "ravindrajadeja_img.jpg"
),

(
    "Dwayne Bravo",
    "All Rounder",
    "2011 - 2022",
    "Purple Cap Winner",
    "dbravo_img.jpg"
),

(
    "Faf du Plessis",
    "Batter",
    "2011 - 2021",
    "Mr. Consistent",
    "faf_img.jpg"
),

(
    "Ruturaj Gaikwad",
    "Opening Batsman",
    "2019 - Present",
    "Current Captain",
    "ruturaj_img.jpg"
),

(
    "Ambati Rayudu",
    "Middle-order Batsman",
    "2018 - 2023",
    "Versatile",
    "rayudu_img.jpg"
),

(
    "Mike Hussey",
    "Opening Batsman",
    "2008 - 2013, 2015",
    "Consistent",
    "mhussey_img.jpg"
),

(
    "Ravichandran Ashwin",
    "Off-Spinner",
    "2009 - 2015, 2025",
    "Intelligent",
    "ashwin_img.jpg"
)

]


cursor.execute("DELETE FROM legends")

cursor.executemany("""
INSERT INTO legends
(name, role, years, achievement, image)
VALUES (?, ?, ?, ?, ?)
""", legends)

conn.commit()
conn.close()

print("Legends Inserted Successfully!")