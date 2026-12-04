from contextlib import closing
import os

from flask import Flask, flash, redirect, render_template, request, url_for

from database import get_db_connection

# --------------------------------------------------
# Flask App
# --------------------------------------------------

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "csk_legacy_dev_secret_key")

RESULT_BADGES = {
    "Champions": "Champions 🏆",
    "Runners-up": "Runner-Up 🥈",
    "Semi-finalists": "Semi-Finalists",
    "Playoffs": "Playoffs",
    "League Stage": "League Stage",
    "Suspended": "Suspended 🚫",
}


# Main Route
@app.route("/")
@app.route("/home")
def home():
    with closing(get_db_connection()) as conn:
        legends = conn.execute("SELECT * FROM legends ORDER BY id").fetchall()
        total_titles = conn.execute(
            "SELECT COUNT(*) FROM seasons WHERE result = 'Champions'"
        ).fetchone()[0]
        total_legends = conn.execute("SELECT COUNT(*) FROM legends").fetchone()[0]
        total_matches = conn.execute("SELECT COUNT(*) FROM matches").fetchone()[0]
        total_seasons = conn.execute("SELECT COUNT(*) FROM seasons").fetchone()[0]

    return render_template(
        "home.html",
        legends=legends,
        total_titles=total_titles,
        total_legends=total_legends,
        total_matches=total_matches,
        total_seasons=total_seasons,
    )


# History Route
@app.route("/history")
def history():
    return render_template("history.html")


# Legends Route
@app.route("/legends")
def legends():
    with closing(get_db_connection()) as conn:
        legends_list = conn.execute("SELECT * FROM legends ORDER BY id").fetchall()

    return render_template("legends.html", legends=legends_list)


# Seasons Route
@app.route("/seasons")
def seasons():
    with closing(get_db_connection()) as conn:
        seasons_list = conn.execute(
            "SELECT * FROM seasons ORDER BY year"
        ).fetchall()

    return render_template("seasons.html", seasons=seasons_list)


# Matches Route
@app.route("/matches")
def matches():
    with closing(get_db_connection()) as conn:
        matches_list = conn.execute(
            "SELECT * FROM matches ORDER BY year"
        ).fetchall()

    return render_template("matches.html", matches=matches_list)


# Stats Route
@app.route("/stats")
def stats():
    with closing(get_db_connection()) as conn:
        total_legends = conn.execute("SELECT COUNT(*) FROM legends").fetchone()[0]
        total_seasons = conn.execute("SELECT COUNT(*) FROM seasons").fetchone()[0]
        total_matches = conn.execute("SELECT COUNT(*) FROM matches").fetchone()[0]
        total_titles = conn.execute(
            "SELECT COUNT(*) FROM seasons WHERE result = 'Champions'"
        ).fetchone()[0]
        runner_ups = conn.execute(
            "SELECT COUNT(*) FROM seasons WHERE result = 'Runners-up'"
        ).fetchone()[0]
        league_stage = conn.execute(
            "SELECT COUNT(*) FROM seasons WHERE result = 'League Stage'"
        ).fetchone()[0]

    return render_template(
        "stats.html",
        total_legends=total_legends,
        total_seasons=total_seasons,
        total_matches=total_matches,
        total_titles=total_titles,
        runner_ups=runner_ups,
        league_stage=league_stage,
    )


# Gallery Route
@app.route("/gallery")
def gallery():
    with closing(get_db_connection()) as conn:
        gallery_items = conn.execute(
            "SELECT * FROM gallery ORDER BY id"
        ).fetchall()

    return render_template("gallery.html", gallery_items=gallery_items)


# About Route
@app.route("/about")
def about():
    return render_template("about.html")


# Fan Zone Route
@app.route("/fan-zone", methods=["GET", "POST"])
def fan_zone():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        message = request.form.get("message", "").strip()

        if not name or not message:
            flash("Please enter both your name and your CSK story.", "danger")
            return redirect(url_for("fan_zone") + "#share-story")

        if len(name) > 80 or len(message) > 500:
            flash(
                "Name must be under 80 characters and story under 500 characters.",
                "danger",
            )
            return redirect(url_for("fan_zone") + "#share-story")

        with closing(get_db_connection()) as conn:
            conn.execute(
                "INSERT INTO fan_stories (name, message) VALUES (?, ?)",
                (name, message),
            )
            conn.commit()

        flash("Thank you! Your CSK story has been added to the Yellow Army wall.", "success")
        return redirect(url_for("fan_zone") + "#share-story")

    with closing(get_db_connection()) as conn:
        fan_stories = conn.execute(
            "SELECT * FROM fan_stories ORDER BY id DESC LIMIT 12"
        ).fetchall()

    return render_template("fan_zone.html", fan_stories=fan_stories)


# Squads Route
@app.route("/squads")
def squads():
    with closing(get_db_connection()) as conn:
        squad_data = conn.execute(
            "SELECT * FROM squads ORDER BY year, player_name"
        ).fetchall()
        seasons_data = conn.execute(
            "SELECT year, captain, result FROM seasons ORDER BY year"
        ).fetchall()

    squads_by_year = {}
    for player in squad_data:
        year = player["year"]
        squads_by_year.setdefault(year, []).append(player["player_name"])

    squad_info = {}
    champion_years = set()
    for season in seasons_data:
        year = season["year"]
        raw_result = season["result"]
        if raw_result == "Champions":
            champion_years.add(year)
        squad_info[year] = {
            "captain": season["captain"],
            "result": RESULT_BADGES.get(raw_result, raw_result),
        }

    default_year = max(squads_by_year.keys(), default=2026)

    return render_template(
        "squads.html",
        squads_by_year=squads_by_year,
        squad_info=squad_info,
        champion_years=champion_years,
        default_year=default_year,
    )


# Legend Card Route
@app.route("/legend/<int:legend_id>")
def legend_detail(legend_id):
    with closing(get_db_connection()) as conn:
        legend = conn.execute(
            "SELECT * FROM legends WHERE id = ?",
            (legend_id,),
        ).fetchone()

    if legend is None:
        return render_template("404.html"), 404

    return render_template("legend_detail.html", legend=legend)


# Error Handling Routes
@app.errorhandler(404)
def page_not_found(error):
    return render_template("404.html"), 404


@app.errorhandler(500)
def internal_server_error(error):
    return render_template("500.html"), 500


if __name__ == "__main__":
    debug_mode = os.environ.get("FLASK_DEBUG", "false").lower() == "true"
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=debug_mode)
