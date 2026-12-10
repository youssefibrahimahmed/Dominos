import pygame
from gui.computer_hand import draw_computer_hand
from gui.player_hand import draw_player_hand
from gui.board import draw_board
from gui.game_control import draw_game_control
from gui.colors import TABLE_GREEN, TABLE_DARK, TABLE_FRAME
from gui.boneyard import draw_boneyard

def draw_game_board(screen,computer_count,hand,board,boneyard_count):
    width=screen.get_width()
    height=screen.get_height()
    
    # table frame
    
    pygame.draw.rect(
        screen,
        TABLE_FRAME,
        (30,20,width-60,height-40),
        border_radius=25
    )
    
    # body
    pygame.draw.rect(
        screen,
        TABLE_GREEN,
        (45,35,width-90,height-70),
        border_radius=20
    )
    
    # computer area
    pygame.draw.rect(
        screen,
        TABLE_DARK,
        (75,60,width-150,150),
        border_radius=15
    )
    
    # board area
    pygame.draw.rect(
        screen,
        '#E8BD78',
        (75,230,width-150,270),
        width=1,
        border_radius=15
    )
    
    # player area
    pygame.draw.rect(
        screen,
        TABLE_DARK,
        (75,520,width-150,140),
        border_radius=15
    )
    draw_computer_hand(screen, 100, 100, computer_count)

    draw_board(screen, 340, board)

    tile_rects=draw_player_hand(screen, 550, hand)
    
    draw_button,pass_button=draw_game_control(screen)
    
    draw_boneyard(screen, 110, 100, boneyard_count)
    
    return tile_rects, draw_button,pass_button