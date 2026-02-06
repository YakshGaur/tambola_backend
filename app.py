import uuid
from flask import Flask, jsonify, request
from flask_cors import CORS
from game import TambolaGame

app = Flask(__name__)
CORS(app)  # Enable CORS if your frontend needs it

# In-memory game storage (for production, swap this with Redis or a DB)
games = {}


def get_game_or_404(game_id):
    game = games.get(game_id)
    if not game:
        return None, jsonify({"error": "Game not found"}), 404
    return game, None, None


@app.route("/game/start", methods=["POST"])
def start_game():
    game_id = str(uuid.uuid4())
    game = TambolaGame()
    games[game_id] = game
    return jsonify({"message": "Game started", "game_id": game_id})


@app.route("/game/state/<game_id>", methods=["GET"])
def game_state(game_id):
    game, resp, status = get_game_or_404(game_id)
    if not game:
        return resp, status
    return jsonify(game.state())


@app.route("/game/call/<game_id>", methods=["POST"])
def call_number(game_id):
    game, resp, status = get_game_or_404(game_id)
    if not game:
        return resp, status
    number = game.call_number()
    return jsonify({"number": number})


@app.route("/game/mark/<game_id>", methods=["POST"])
def mark_number(game_id):
    game, resp, status = get_game_or_404(game_id)
    if not game:
        return resp, status

    data = request.get_json(silent=True)
    if not data or "number" not in data:
        return jsonify({"error": "Missing 'number' in request"}), 400

    number = data["number"]
    success = game.mark_number(number)
    return jsonify({"marked": success})


@app.route("/game/claim/<game_id>", methods=["POST"])
def claim(game_id):
    game, resp, status = get_game_or_404(game_id)
    if not game:
        return resp, status

    data = request.get_json(silent=True)
    if not data or "claim" not in data:
        return jsonify({"error": "Missing 'claim' in request"}), 400

    claim_type = data["claim"]
    valid = game.validate_claim(claim_type)
    return jsonify({"valid": valid})


# Global error handlers
@app.errorhandler(404)
def not_found(e):
    return jsonify({"error": "Not found"}), 404


@app.errorhandler(500)
def server_error(e):
    return jsonify({"error": "Server error", "details": str(e)}), 500