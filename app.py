from flask import Flask, jsonify, render_template, request, session

app = Flask(__name__)
app.secret_key = "change-this-secret-key"  # needed for session (best scores)

GAMES = {
    "dodger": "Space Dodger",
    "snake": "Cosmic Snake 3D",
    "whack": "Whack-an-Alien",
}
MAX_SCORE = 100000


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/scores")
def get_scores():
    return jsonify(best=session.get("best", {}))


@app.route("/api/score", methods=["POST"])
def save_score():
    data = request.get_json(silent=True) or {}
    game = data.get("game")
    score = data.get("score")

    valid = (
        game in GAMES
        and isinstance(score, int)
        and not isinstance(score, bool)
        and 0 <= score <= MAX_SCORE
    )
    if not valid:
        return jsonify(error="Invalid score"), 400

    best = session.get("best", {})
    previous = best.get(game, 0)
    new_record = score > previous
    if new_record:
        best[game] = score
        session["best"] = best

    return jsonify(new_record=new_record, best=best.get(game, previous))


if __name__ == "__main__":
    app.run(debug=True)