import pygame
from gui.colors import WARM_GOLD, BG_MAIN

def draw_game_control(screen):
    draw_button = pygame.Rect(110,550, 220,60)
   
    pass_button = pygame.Rect(
        screen.get_width()-330,
        560,220,60
    )
    
    # draw button 
    pygame.draw.rect(
        screen,
        WARM_GOLD,
        draw_button,
        border_radius=10
    )
    
    # pass button 
    pygame.draw.rect(
        screen,
        WARM_GOLD,
        pass_button,
        width=2,
        border_radius=10
    )
    
    font = pygame.font.SysFont("Arial", 22, bold=True)
    
    draw_text = font.render("DRAW TILE", True, BG_MAIN)

    pass_text = font.render("PASS TURN", True, WARM_GOLD)
    
    screen.blit(
    draw_text,
    draw_text.get_rect(center=draw_button.center)
    )

    screen.blit(
        pass_text,
        pass_text.get_rect(center=pass_button.center)
    )

    return draw_button, pass_button