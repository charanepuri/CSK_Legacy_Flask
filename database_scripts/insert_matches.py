import os
import sqlite3

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "csk.db")

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

matches = [
    (2008, "Kings XI Punjab", "Mumbai", "Won", "MS Dhoni's 33-ball 65* announced CSK's arrival in IPL"),
    (2010, "Mumbai Indians", "Navi Mumbai", "Won", "CSK won their maiden IPL title"),
    (2011, "Royal Challengers Bangalore", "Chennai", "Won", "CSK became the first team to defend the IPL title"),
    (2012, "Royal Challengers Bangalore", "Chennai", "Won", "Murali Vijay's 113 powered CSK to a record total"),
    (2013, "Sunrisers Hyderabad", "Hyderabad", "Won", "Dhoni's iconic last-over six chase"),
    (2018, "Sunrisers Hyderabad", "Mumbai", "Won", "Shane Watson's unbeaten 117 in the IPL Final"),
    (2018, "Royal Challengers Bangalore", "Bengaluru", "Won", "Dhoni's masterclass 70* off 34 balls"),
    (2019, "Rajasthan Royals", "Jaipur", "Won", "Dhoni entered the field during a controversial no-ball incident"),
    (2021, "Kolkata Knight Riders", "Dubai", "Won", "CSK won their fourth IPL title"),
    (2023, "Gujarat Titans", "Ahmedabad", "Won", "Ravindra Jadeja's last-two-ball heroics secured the fifth title"),
    (2023, "Lucknow Super Giants", "Chennai", "Won", "CSK's first home match at Chepauk after 1426 days"),
    (2024, "Mumbai Indians", "Mumbai", "Won", "MS Dhoni's 20 runs in 4 balls stunned Wankhede"),
]

cursor.execute("DELETE FROM matches")
cursor.execute("DELETE FROM sqlite_sequence WHERE name = 'matches'")

cursor.executemany(
    """
    INSERT INTO matches (year, opponent, venue, result, highlight)
    VALUES (?, ?, ?, ?, ?)
    """,
    matches,
)

conn.commit()
conn.close()

print("Matches Added Successfully!")
