import pygame

from gui.winner_modal import draw_winner_modal
from game import Game
from gui.colors import BG_MAIN
from gui.game_board import draw_game_board

pygame.init()

screen = pygame.display.set_mode((1280, 720))
pygame.display.set_caption("Domino Arena")

clock = pygame.time.Clock()

game = Game()
game.start_game()

running = True

tile_rects = []

draw_button = pygame.Rect(0, 0, 0, 0)
pass_button = pygame.Rect(0, 0, 0, 0)

restart_button = pygame.Rect(0, 0, 0, 0)
exit_button = pygame.Rect(0, 0, 0, 0)

computer_time = None

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False
            break

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:

            # WINNER

            if game.game_over:

                if restart_button.collidepoint(event.pos):

                    game = Game()
                    game.start_game()

                    computer_time = None
                    tile_rects = []

                elif exit_button.collidepoint(event.pos):

                    running = False
                    break

                continue

            #  Human Turn

            if game.current_player == game.human_player and not game.game_over:

                # Draw Tile

                if draw_button.collidepoint(event.pos):

                    game.draw_tile(game.human_player)
                    continue

                # Pass Turn

                if pass_button.collidepoint(event.pos):

                    if len(game.board) > 0:

                        left = game.board[0].get_values()[0]
                        right = game.board[-1].get_values()[1]

                        remaining = game.domino_set.get_remaining_tiles()

                        if not game.human_player.has_valid_move(left, right) and len(remaining) == 0:

                            game.draw_tile(game.human_player)

                        else:
                            print("Cannot Pass Turn")

                    continue

                # Play Tile

                for i, rect in enumerate(tile_rects):

                    if rect.collidepoint(event.pos):

                        tile = game.human_player.get_hand()[i]

                        if game.is_valid_move(tile, 'right'):

                            game.play_tile(
                                game.human_player,
                                tile,
                                'right'
                            )

                        elif game.is_valid_move(tile, 'left'):

                            game.play_tile(
                                game.human_player,
                                tile,
                                'left'
                            )

                        else:
                            print("Invalid Move")

                        break

    if not running:
        break

    #  Computer Turn

    if game.current_player == game.computer_player and not game.game_over:

        if computer_time is None:

            computer_time = pygame.time.get_ticks()

        if pygame.time.get_ticks() - computer_time >= 1000:

            if len(game.board) == 0:

                left = None
                right = None

            else:

                left = game.board[0].left
                right = game.board[-1].right

            tile = game.computer_player.choose_tile(left, right)

            if tile is not None:

                if game.is_valid_move(tile, 'right'):

                    game.play_tile(
                        game.computer_player,
                        tile,
                        'right'
                    )

                elif game.is_valid_move(tile, 'left'):

                    game.play_tile(
                        game.computer_player,
                        tile,
                        'left'
                    )

            else:

                game.draw_tile(game.computer_player)

            computer_time = None

    else:

        computer_time = None

    # Draw GUI

    screen.fill(BG_MAIN)

    tile_rects, draw_button, pass_button = draw_game_board(
        screen,
        len(game.computer_player.get_hand()),
        game.human_player.get_hand(),
        game.board,
        len(game.domino_set.get_remaining_tiles())
    )

    #  Draw Winner Modal

    if game.game_over:

        restart_button, exit_button = draw_winner_modal(
            screen,
            game
        )

    pygame.display.flip()

    clock.tick(60)

pygame.quit()


# python pygame_main.py