from game import Game


game = Game()
game.start_game()


while not game.game_over:
    print("\n========================================")
    print("Board:", " ".join(str(t) for t in game.board))
    print("Remaining:", len(game.domino_set.get_remaining_tiles()))
    print("Computer Tiles:", len(game.computer_player.hand))

    player = game.current_player

    if len(game.board) == 0:
        left = None
        right = None
    else:
        left = game.board[0].left
        right = game.board[-1].right

    # ==================== Human Turn ====================

    if player == game.human_player:
        print("\nYour Turn")
        print("Your Hand:")

        for index, tile in enumerate(player.hand):
            print(index, ":", tile)

        if game.board and not player.has_valid_move(left, right):
            input("No valid move. Press Enter to draw or pass...")

            tile = game.draw_tile(player)

            if tile is not None:
                print("You Drew:", tile)
            elif not game.game_over:
                print("Turn Skipped")

            continue

        try:
            index = int(input("Choose Tile Index: "))
        except ValueError:
            print("Enter a valid number")
            continue

        if index < 0 or index >= len(player.hand):
            print("Invalid Index")
            continue

        tile = player.select_tile(index)

        side = input("Choose Side (left/right): ").strip().lower()

        if game.play_tile(player, tile, side):
            print("You Played:", tile)
        else:
            print("Invalid Move. Try Again")

    # ==================== Computer Turn ====================

    else:
        input("\nPress Enter for Computer Turn...")

        tile = player.choose_tile(left, right)

        if tile is not None:
            if game.is_valid_move(tile, "left"):
                side = "left"
            else:
                side = "right"

            if game.play_tile(player, tile, side):
                print("Computer Played:", tile)
                print("Side:", side)
            else:
                raise RuntimeError("Computer move failed")

        else:
            drawn = game.draw_tile(player)

            if drawn is not None:
                print("Computer Drew a Tile")
            elif not game.game_over:
                print("Computer Skipped Turn")

# ==================== Game Result ====================

print("\n========================================")
print("GAME OVER")

print("Final Board:", " ".join(str(t) for t in game.board))
print("Human Score:", game.calculate_score(game.human_player))
print("Computer Score:", game.calculate_score(game.computer_player))

if game.winner is None:
    print("DRAW!")
elif game.winner == game.human_player:
    print("YOU WIN!")
else:
    print("COMPUTER WINS!")
