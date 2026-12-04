import os
import sqlite3

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "csk.db")

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

legends = [
    (
        "MS Dhoni",
        "Captain • Wicket Keeper",
        "2008 - Present",
        "5 IPL Titles, Legend, Face Of CSK",
        "Widely regarded as Captain Cool, MS Dhoni is the heart and soul of Chennai Super Kings, leading the franchise to five IPL titles and two Champions League T20 trophies with calm tactical mastery and iconic finishes.",
        "dhoni_img.jpg",
    ),
    (
        "Suresh Raina",
        "Batter",
        "2008 - 2021",
        "Mr. IPL",
        "Known as Chinna Thala and Mr. IPL, Suresh Raina was CSK's leading run-scorer for over a decade, delivering explosive left-handed knocks, agile fielding, and crucial playoff performances.",
        "sureshraina_img.jpg",
    ),
    (
        "Ravindra Jadeja",
        "All Rounder",
        "2012 - Present",
        "2023 Final Hero",
        "Sir Ravindra Jadeja has been a three-dimensional match-winner for CSK with incisive left-arm spin, electric fielding, and unforgettable lower-order finishes including the historic 2023 IPL Final.",
        "ravindrajadeja_img.jpg",
    ),
    (
        "Dwayne Bravo",
        "All Rounder",
        "2011 - 2022",
        "Purple Cap Winner",
        "A two-time Purple Cap winner and death-overs specialist, Dwayne Bravo brought unmatched energy, slower-ball mastery, and championship pedigree to the Yellow Army.",
        "dbravo_img.jpg",
    ),
    (
        "Faf du Plessis",
        "Batter",
        "2011 - 2021",
        "Mr. Consistent",
        "Faf du Plessis anchored CSK's top order with grit and class across multiple title-winning campaigns, including a Player of the Match knock in the 2021 IPL Final.",
        "faf_img.jpg",
    ),
    (
        "Ruturaj Gaikwad",
        "Opening Batsman",
        "2019 - Present",
        "Current Captain",
        "Orange Cap winner in 2021 and CSK's current captain, Ruturaj Gaikwad blends classical timing with modern consistency at the top of the order.",
        "ruturaj_img.jpg",
    ),
    (
        "Ambati Rayudu",
        "Middle-order Batsman",
        "2018 - 2023",
        "Versatile",
        "A fearless middle-order batter who thrived under pressure, Ambati Rayudu played pivotal innings in CSK's 2018, 2021, and 2023 championship runs.",
        "rayudu_img.jpg",
    ),
    (
        "Mike Hussey",
        "Opening Batsman",
        "2008 - 2013, 2015",
        "Consistent",
        "Mr. Cricket gave CSK rock-solid starts from the inaugural 2008 season onward, winning the Orange Cap in 2013 and later serving as the team's batting coach.",
        "mhussey_img.jpg",
    ),
    (
        "Ravichandran Ashwin",
        "Off-Spinner",
        "2009 - 2015, 2025",
        "Intelligent",
        "Chennai's local hero and powerplay tactician, R. Ashwin spearheaded CSK's spin attack with carrom balls and fearless variations during the back-to-back title era.",
        "ashwin_img.jpg",
    ),
]

cursor.execute("DELETE FROM legends")
cursor.execute("DELETE FROM sqlite_sequence WHERE name = 'legends'")

cursor.executemany(
    """
    INSERT INTO legends (name, role, years, achievement, description, image)
    VALUES (?, ?, ?, ?, ?, ?)
    """,
    legends,
)

conn.commit()
conn.close()

print("Legends Inserted Successfully!")
