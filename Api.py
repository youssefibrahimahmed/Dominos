from flask import Flask, jsonify, request
from flask_cors import CORS
from game import Game

app = Flask(__name__)

CORS(app, origins=[
    "http://localhost:5173",
    "http://127.0.0.1:5173"
])

game = Game()

def serialize_tile(tile):
    left,right=tile.get_values()

    return {
        "id": f"{min(left, right)}-{max(left, right)}",
        "left": left,
        "right": right
    }

def get_game_state():
    if game.winner== game.human_player:
        winner='human'
        
    elif game.winner==game.computer_player:
        winner='computer'
        
    else:
        winner=None
        
    return {
        "playerHand" :[
            serialize_tile(tile)
            for tile in game.human_player.get_hand()
        ],
        
        "computerCount" : len(game.computer_player.get_hand()),
        
        "board":[
            serialize_tile(tile)
            for tile in game.board
        ],
        
        "boneyardCount": len(game.domino_set.get_remaining_tiles()),
        
        "currentTurn":(
            "human"
            if game.current_player== game.human_player
            else "computer"
        ),
        
        "gameOver":(game.game_over),
        
        "winner":winner
    }

@app.get("/")
def home():
    return jsonify({
        "message": "Domino API is Running"
    })

@app.post("/start")
def start_game():

    game.start_game()

    return jsonify(get_game_state())

@app.get("/state")
def get_state():

    if game.current_player is None:
        return jsonify({"error": "Game not started"}), 400

    return jsonify(get_game_state())


@app.post("/play")
def play_tile():

    data = request.get_json()

    tile_id = data.get("tileId")
    side = data.get("side")

    if game.game_over:
        return jsonify({"error": "Game Over"}), 400

    if game.current_player != game.human_player:
        return jsonify({"error": "Not Your Turn"}), 400

    for tile in game.human_player.get_hand():

        if serialize_tile(tile)["id"] == tile_id:

            success = game.play_tile(
                game.human_player,
                tile,
                side
            )

            if success:
                return jsonify(get_game_state())

            return jsonify({"error": "Invalid Move"}), 400

    return jsonify({"error": "Tile Not Found"}), 404

@app.post("/computer")
def computer_turn():

    if game.game_over:
        return jsonify(get_game_state())

    if game.current_player != game.computer_player:
        return jsonify({"error": "Not Computer Turn"}), 400

    if len(game.board) == 0:
        left = None
        right = None

    else:
        left = game.board[0].left
        right = game.board[-1].right

    tile = game.computer_player.choose_tile(left, right)

    if tile is not None:

        if game.is_valid_move(tile, "right"):
            game.play_tile(
                game.computer_player,
                tile,
                "right"
            )

        elif game.is_valid_move(tile, "left"):
            game.play_tile(
                game.computer_player,
                tile,
                "left"
            )

    else:
        game.draw_tile(game.computer_player)

    return jsonify(get_game_state())

@app.post("/draw")
def draw_tile():

    if game.game_over:
        return jsonify({"error": "Game Over"}), 400

    if game.current_player != game.human_player:
        return jsonify({"error": "Not Your Turn"}), 400

    game.draw_tile(game.human_player)

    return jsonify(get_game_state())


@app.post("/pass")
def pass_turn():

    if game.game_over:
        return jsonify({"error": "Game Over"}), 400

    if game.current_player != game.human_player:
        return jsonify({"error": "Not Your Turn"}), 400

    if len(game.domino_set.get_remaining_tiles()) > 0:
        return jsonify({"error": "Cannot Pass Turn"}), 400

    game.draw_tile(game.human_player)

    return jsonify(get_game_state())
if __name__ == "__main__":
    app.run(port=5000, debug=True)