from flask import Flask, render_template
import sqlite3
import os

# --------------------------------------------------
# Database Configuration
# --------------------------------------------------

BASE_DIR = os.path.dirname(
    os.path.abspath(__file__)
)

DATABASE = os.path.join(
    BASE_DIR,
    "csk.db"
)


def get_db_connection():

    conn = sqlite3.connect(
        DATABASE
    )

    conn.row_factory = sqlite3.Row

    return conn


# --------------------------------------------------
# Flask App
# --------------------------------------------------

app = Flask(__name__)

# app.secret_key = "csk_legacy_secret_key"

# Main Route
@app.route('/')
@app.route('/home')
def home():

    conn = get_db_connection()

    legends = conn.execute(
        "SELECT * FROM legends"
    ).fetchall()

    total_titles = conn.execute("""
    SELECT COUNT(*)
    FROM seasons
    WHERE result='Champions'
    """).fetchone()[0]

    total_legends = conn.execute("""
    SELECT COUNT(*)
    FROM legends
    """).fetchone()[0]

    total_matches = conn.execute("""
    SELECT COUNT(*)
    FROM matches
    """).fetchone()[0]

    conn.close()

    return render_template(
        'home.html',
        legends=legends,
        total_titles=total_titles,
        total_legends=total_legends,
        total_matches=total_matches
    )

# History Route
@app.route('/history')
def history():
    return render_template('history.html')

# Legends Route
@app.route('/legends')
def legends():

    conn = get_db_connection()

    legends = conn.execute("""
        SELECT *
        FROM legends
    """).fetchall()

    conn.close()

    return render_template(
        'legends.html',
        legends=legends
    )

# Seasons Route
@app.route('/seasons')
def seasons():

    conn = get_db_connection()

    seasons = conn.execute("""
    SELECT * FROM seasons
    ORDER BY year
    """).fetchall()

    conn.close()

    return render_template(
        'seasons.html',
        seasons=seasons
    )

# Matches Route
@app.route('/matches')
def matches():

    conn = get_db_connection()

    matches = conn.execute("""
    SELECT * FROM matches
    ORDER BY year
    """).fetchall()

    conn.close()

    return render_template(
        'matches.html',
        matches=matches
    )
    
# Stats Route
@app.route('/stats')
def stats():
    conn = get_db_connection()
    
    total_legends = conn.execute(
        "SELECT COUNT(*) FROM legends"
    ).fetchone()[0]
    
    total_seasons = conn.execute(
        "SELECT COUNT(*) FROM seasons"
    ).fetchone()[0]
    
    total_matches = conn.execute(
        "SELECT COUNT(*) FROM matches"
    ).fetchone()[0]
    
    total_titles = conn.execute(
        """ SELECT COUNT(*) 
        FROM seasons 
        WHERE result ='Champions'"""
    ).fetchone()[0]

    runner_ups = conn.execute("""
        SELECT COUNT(*)
        FROM seasons
        WHERE result='Runners-up'
        """).fetchone()[0]

    league_stage = conn.execute("""
    SELECT COUNT(*)
    FROM seasons
    WHERE result='League Stage'
    """).fetchone()[0]

    conn.close()
    
    return render_template(
        'stats.html',
        total_legends=total_legends,
        total_seasons=total_seasons,
        total_matches=total_matches,
        total_titles=total_titles,
        runner_ups=runner_ups,
        league_stage=league_stage
    )

# Gallery Route
@app.route('/gallery')
def gallery():

    conn = get_db_connection()

    gallery_items = conn.execute("""
    SELECT * FROM gallery
    """).fetchall()

    conn.close()

    return render_template(
        'gallery.html',
        gallery_items=gallery_items
    )

# About Route
@app.route('/about')
def about():
    return render_template('about.html')

# Fan Zone Route
@app.route('/fan-zone')
def fan_zone():
    return render_template('fan_zone.html')

# Squads Route
@app.route('/squads')
def squads():

    conn = get_db_connection()

    squad_data = conn.execute("""
        SELECT *
        FROM squads
        ORDER BY year, player_name
    """).fetchall()

    conn.close()

    squads_by_year = {}

    for player in squad_data:

        year = player['year']

        if year not in squads_by_year:
            squads_by_year[year] = []

        squads_by_year[year].append(
            player['player_name']
        )

    squad_info = {

        2008: {
            "captain": "MS Dhoni",
            "result": "Runner-Up 🥈"
        },

        2009: {
            "captain": "MS Dhoni",
            "result": "Semi-Finalists"
        },
        2010: {
            "captain": "MS Dhoni",
            "result": "Champions 🏆"
        },

        2011: {
            "captain": "MS Dhoni",
            "result": "Champions 🏆"
        },

        2012: {
            "captain": "MS Dhoni",
            "result": "Runner-Up 🥈"
        },

        2013: {
            "captain": "MS Dhoni",
            "result": "Runner-Up 🥈"
        },

        2014: {
            "captain": "MS Dhoni",
            "result": "Playoffs"
        },

        2015: {
            "captain": "MS Dhoni",
            "result": "Runner-Up 🥈"
        },
        2016: {
            "captain": "-",
            "result": "Suspended 🚫"
        },

        2017: {
            "captain": "-",
            "result": "Suspended 🚫"
        },

        2018: {
            "captain": "MS Dhoni",
            "result": "Champions 🏆"
        },

        2019: {
            "captain": "MS Dhoni",
            "result": "Runner-Up 🥈"
        },

        2020: {
            "captain": "MS Dhoni",
            "result": "League Stage"
        },
        2021: {
            "captain": "MS Dhoni",
            "result": "Champions 🏆"
        },

        2022: {
            "captain": "Ravindra Jadeja / MS Dhoni",
            "result": "League Stage"
        },

        2023: {
            "captain": "MS Dhoni",
            "result": "Champions 🏆"
        },

        2024: {
            "captain": "Ruturaj Gaikwad",
            "result": "League Stage"
        },

        2025: {
            "captain": "Ruturaj Gaikwad / MS Dhoni",
            "result": "League Stage"
        },

        2026: {
            "captain": "Ruturaj Gaikwad",
            "result": "League Stage"
        },
    }

    return render_template(
        'squads.html',
        squads_by_year=squads_by_year,
        squad_info=squad_info
    )

# Legend Card Route
@app.route('/legend/<int:legend_id>')
def legend_detail(legend_id):

    conn = get_db_connection()

    legend = conn.execute("""
        SELECT *
        FROM legends
        WHERE id = ?
    """, (legend_id,)
    ).fetchone()

    conn.close()

    if legend is None:

        return render_template(
            '404.html'
        ), 404

    return render_template(
        'legend_detail.html',
        legend=legend
    )
    
# Error Handling Route
@app.errorhandler(404)
def page_not_found(error):
    return render_template('404.html'), 404

     
if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )