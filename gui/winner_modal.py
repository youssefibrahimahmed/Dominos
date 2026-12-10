import pygame

from gui.colors import BG_MAIN, WARM_GOLD, TILE_LIGHT

def draw_winner_modal(screen,game):
    width=screen.get_width()
    height=screen.get_height()
    
    overlay = pygame.Surface((width,height),pygame.SRCALPHA)
    
    overlay.fill((0,0,0,180))
    
    screen.blit(overlay,(0,0))
    
    
    modal =pygame.Rect(
        (width-400)//2,
        (height-340)//2,
        440,
        330
    )
    
    pygame.draw.rect(
        screen,
        BG_MAIN,
        modal,
        border_radius=20
    )
    
    pygame.draw.rect(
        screen,
        WARM_GOLD,
        modal,
        width=2,
        border_radius=20
    )
    
    if game.winner==game.human_player:
        message="YOU WIN!"
    
    elif game.winner==game.computer_player:
        message="YOU LOSS"
    
    else:
        message="DRAW"
    
    font = pygame.font.SysFont("Arial", 42, bold=True)

    text = font.render(message, True, WARM_GOLD)

    text_rect = text.get_rect(
        center=(width // 2, modal.top + 80)
    )

    restart_button = pygame.Rect(
        width // 2 - 140,
        modal.top + 155,
        280,
        55
    )

    exit_button = pygame.Rect(
        width // 2 - 140,
        modal.top + 230,
        280,
        55
    )
    
    
    pygame.draw.rect(
        screen,
        WARM_GOLD,
        restart_button,
        border_radius=10
    )

    pygame.draw.rect(
        screen,
        WARM_GOLD,
        exit_button,
        width=2,
        border_radius=10
    )
    
    button_font = pygame.font.SysFont(
        "Arial", 22, bold=True
    )

    restart_text = button_font.render(
        "PLAY AGAIN", True, BG_MAIN
    )

    exit_text = button_font.render(
        "EXIT GAME", True, WARM_GOLD
    )

    screen.blit(
        restart_text,
        restart_text.get_rect(center=restart_button.center)
    )

    screen.blit(
        exit_text,
        exit_text.get_rect(center=exit_button.center)
    )

    screen.blit(text, text_rect)
    return restart_button, exit_button