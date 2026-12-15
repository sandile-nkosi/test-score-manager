import os
import hmac

from flask import Flask, request, jsonify

from database import (
    init_db,
    save_scores,
    get_score,
    get_top_scores
)

app = Flask(__name__)

API_KEY = os.environ.get("API_KEY")

init_db()


# Simple API key authentication
@app.before_request
def authenticate():

    if not API_KEY:
        return jsonify({"error": "API key not configured"}), 500

    supplied_key = request.headers.get("X-API-Key", "")

    if not hmac.compare_digest(supplied_key, API_KEY):
        return jsonify({"error": "Unauthorised access"}), 401


# POST: Add a new score
@app.route("/scores", methods=["POST"])
def add_score():

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Invalid JSON data"}), 400

    name = data.get("name")
    score = data.get("score")

    if not isinstance(name, str) or not name.strip():
        return jsonify({"error": "A valid name is required"}), 400

    if type(score) is not int or score < 0:
        return jsonify({"error": "Score must be a non-negative integer"}), 400

    save_scores([(name.strip(), score)])

    return jsonify({
        "message": "Score saved successfully",
        "name": name.strip(),
        "score": score
    }), 201


# GET: Retrieve a specific person's score
@app.route("/scores/<path:name>", methods=["GET"])
def retrieve_score(name):

    result = get_score(name)

    if result is None:
        return jsonify({"error": "Person not found"}), 404

    return jsonify({
        "name": result[0],
        "score": result[1]
    }), 200


# GET: Retrieve the top scores
@app.route("/top-scores", methods=["GET"])
def retrieve_top_scores():

    results = get_top_scores()

    if not results:
        return jsonify({
            "message": "No scores available",
            "top_scorers": []
        }), 200

    return jsonify({
        "score": results[0][1],
        "top_scorers": [
            {
                "name": person[0],
                "score": person[1]
            }
            for person in results
        ]
    }), 200


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
