from game import Game

game = Game()
game.start_game()

print("Human:")
for tile in game.human_player.hand:
    print(tile)

print("Computer:")
for tile in game.computer_player.hand:
    print(tile)

print("Remaining:", len(game.domino_set.get_remaining_tiles()))
print("Current Player:", game.current_player.name)
print("Game Over:", game.game_over)
print("\n===== TEST 2: PLAY FIRST TILE =====")

player = game.current_player

tile = player.select_tile(0)

print("Selected Tile:", tile)

print("Valid Move:", game.is_valid_move(tile, "right"))

result = game.play_tile(player, tile, "right")

print("Play Result:", result)

print("Board:")
for tile in game.board:
    print(tile)

print("Human Tiles:", len(game.human_player.hand))
print("Computer Tiles:", len(game.computer_player.hand))
print("Current Player:", game.current_player.name)
print("Game Over:", game.game_over)
print("\n===== TEST 3: COMPUTER TURN =====")

left = game.board[0].left
right = game.board[-1].right

player = game.computer_player
tile = player.choose_tile(left, right)

print("Computer Selected:", tile)

if tile is not None:
    if game.is_valid_move(tile, "left"):
        side = "left"
    else:
        side = "right"

    result = game.play_tile(player, tile, side)
    print("Side:", side)
    print("Play Result:", result)
else:
    print("Computer Has No Valid Move")

print("Board:")
for tile in game.board:
    print(tile)

print("Human Tiles:", len(game.human_player.hand))
print("Computer Tiles:", len(game.computer_player.hand))
print("Current Player:", game.current_player.name)
print("\n===== TEST 4: INVALID MOVE =====")

player = game.current_player

for tile in player.hand:
    if game.is_valid_move(tile, "left") == False:
        print("Selected Tile:", tile)
        print("Valid Move:", game.is_valid_move(tile, "left"))
        result = game.play_tile(player, tile, "left")
        print("Play Result:", result)
        break
else:
    print("No invalid tile found. Run again.")

print("Board Tiles:", len(game.board))
print("Human Tiles:", len(game.human_player.hand))
print("Computer Tiles:", len(game.computer_player.hand))
print("Current Player:", game.current_player.name)

from tile_class import Tile

print("\n===== TEST 5: DRAW TILE =====")

game = Game()
game.start_game()

game.board = [Tile(6, 6)]
game.human_player.hand = [Tile(1, 2), Tile(3, 4)]
game.current_player = game.human_player

player = game.current_player

print("Has Valid Move:", player.has_valid_move(6, 6))
print("Hand Before:", len(player.hand))
print("Remaining Before:", len(game.domino_set.get_remaining_tiles()))

tile = game.draw_tile(player)

print("Drawn Tile:", tile)
print("Hand After:", len(player.hand))
print("Remaining After:", len(game.domino_set.get_remaining_tiles()))
print("Current Player:", game.current_player.name)
print("\n===== TEST 6: SKIP TURN =====")

game = Game()
game.start_game()

game.board = [Tile(6, 6)]
game.human_player.hand = [Tile(1, 2), Tile(3, 4)]
game.computer_player.hand = [Tile(6, 5), Tile(2, 3)]

game.domino_set.get_remaining_tiles().clear()

print("Human Can Play:", game.human_player.has_valid_move(6, 6))
print("Computer Can Play:", game.computer_player.has_valid_move(6, 6))
print("Remaining:", len(game.domino_set.get_remaining_tiles()))

print("Before:", game.current_player.name)

game.draw_tile(game.human_player)

print("After:", game.current_player.name)
print("Game Over:", game.game_over)

print("\n===== TEST 7: CHECK WINNER =====")

game = Game()
game.start_game()

game.board = [Tile(3, 6)]
game.human_player.hand = [Tile(6, 2)]
game.computer_player.hand = [Tile(1, 4), Tile(5, 5)]

print("Human Tiles Before:", len(game.human_player.hand))

tile = game.human_player.select_tile(0)

result = game.play_tile(game.human_player, tile, "right")

print("Play Result:", result)
print("Human Tiles After:", len(game.human_player.hand))
print("Game Over:", game.game_over)

if game.winner is not None:
    print("Winner:", game.winner.name)
else:
    print("Winner: None")

print("\n===== TEST 8: CHECK DRAW =====")

game = Game()
game.start_game()

game.board = [Tile(6, 6)]
game.human_player.hand = [Tile(1, 2), Tile(3, 4)]
game.computer_player.hand = [Tile(4, 5), Tile(2, 5)]

game.domino_set.get_remaining_tiles().clear()

print("Human Can Play:", game.human_player.has_valid_move(6, 6))
print("Computer Can Play:", game.computer_player.has_valid_move(6, 6))
print("Remaining:", len(game.domino_set.get_remaining_tiles()))

print("Check Draw:", game.check_draw())

game.draw_tile(game.human_player)

print("Human Score:", game.calculate_score(game.human_player))
print("Computer Score:", game.calculate_score(game.computer_player))
print("Game Over:", game.game_over)

if game.winner is not None:
    print("Winner:", game.winner.name)
else:
    print("Draw")

print("\n===== TEST 9: TIE =====")

game = Game()
game.start_game()

game.board = [Tile(6, 6)]
game.human_player.hand = [Tile(1, 2), Tile(3, 4)]
game.computer_player.hand = [Tile(1, 4), Tile(2, 3)]

game.domino_set.get_remaining_tiles().clear()

print("Check Draw:", game.check_draw())

game.draw_tile(game.human_player)

print("Human Score:", game.calculate_score(game.human_player))
print("Computer Score:", game.calculate_score(game.computer_player))
print("Game Over:", game.game_over)
print("Winner:", game.winner)


print("\n===== TEST 10: FULL GAME SIMULATION =====")

human_wins = 0
computer_wins = 0
draws = 0

for game_number in range(1, 101):
    game = Game()
    game.start_game()

    for turn in range(100):
        if game.game_over:
            break

        player = game.current_player

        if len(game.board) == 0:
            left = None
            right = None
        else:
            left = game.board[0].left
            right = game.board[-1].right

        tile = None

        if player == game.computer_player:
            tile = player.choose_tile(left, right)
        else:
            for t in player.hand:
                if game.is_valid_move(t, "left") or game.is_valid_move(t, "right"):
                    tile = t
                    break

        if tile is not None:
            if game.is_valid_move(tile, "left"):
                side = "left"
            else:
                side = "right"

            assert game.play_tile(player, tile, side), "Play Failed"

        else:
            drawn = game.draw_tile(player)

            if drawn is None:
                assert game.current_player != player or game.game_over, "Game Stuck"

        all_tiles = (
            game.board
            + game.human_player.hand
            + game.computer_player.hand
            + game.domino_set.get_remaining_tiles()
        )

        assert len(all_tiles) == 28, "Missing or Extra Tiles"

        unique_tiles = set()

        for t in all_tiles:
            unique_tiles.add(tuple(sorted(t.get_values())))

        assert len(unique_tiles) == 28, "Duplicate Tiles"

        for i in range(len(game.board) - 1):
            assert game.board[i].right == game.board[i + 1].left, "Invalid Board"

    assert game.game_over, f"Game {game_number} Did Not Finish"

    if game.winner == game.human_player:
        human_wins += 1
    elif game.winner == game.computer_player:
        computer_wins += 1
    else:
        draws += 1

    print("Game", game_number, "PASSED")

print("\n===== FINAL RESULTS =====")
print("Total Games: 100")
print("Human Wins:", human_wins)
print("Computer Wins:", computer_wins)
print("Draws:", draws)
print("ALL 100 GAMES PASSED")

