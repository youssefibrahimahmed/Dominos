from pathlib import Path

from gui.colors import TILE_LIGHT, TILE_SHADOW,PIP_COLOR 

import pygame
LOGO_PATH = Path(__file__).resolve().parent.parent / "assets" / "Logo3.png"

logo = pygame.image.load(str(LOGO_PATH))



scaled_logo= pygame.transform.smoothscale(
    logo,
    (50,50)
)

PIP_PATTERN ={
    0:[],
    1:[4],
    2:[0,8],
    3:[0,4,8],
    4:[0,2,6,8],
    5:[0,2,4,6,8],
    6:[0,2,3,5,6,8]
}

def draw_half(tile , x,y ,value, size):
    spacing=size/4
    
    for index in PIP_PATTERN[value]:
        row = index//3
        col = index%3
        
        px= x+(col+1)*spacing
        py= y+(row+1)*spacing
        
        pygame.draw.circle(
            tile,
            PIP_COLOR,
            (int(px),int(py)),
            int(size/16)
        )

def draw_tile(screen, x, y, left, right,
              width=80, orientation="vertical",
              faceDown=False):

    height = width * 2

    tile = pygame.Surface(
        (width, height + 8),
        pygame.SRCALPHA
    )

    # Shadow
    pygame.draw.rect(
        tile,
        TILE_SHADOW,
        (0, 8, width, height),
        border_radius=6
    )

    if faceDown:

        # Dark Body
        pygame.draw.rect(
            tile,
            "#0D1418",
            (0, 0, width, height),
            border_radius=6
        )

        pygame.draw.rect(
            tile,
            '#E8BD78',
            (0,0,width,height),
            width=1,
            border_radius=6
        )
        # Logo
        logo_size = int(width * 0.7)

        selected_logo = pygame.transform.smoothscale(
            logo,
            (logo_size, logo_size)
        )

        logo_x = (width - logo_size) // 2
        logo_y = (height - logo_size) // 2

        tile.blit(selected_logo, (logo_x, logo_y))

    else:

        # Light Body
        pygame.draw.rect(
            tile,
            TILE_LIGHT,
            (0, 0, width, height),
            border_radius=6
        )

        # Divider
        pygame.draw.line(
            tile,
            TILE_SHADOW,
            (8, height // 2),
            (width - 8, height // 2),
            2
        )

        # Pips
        draw_half(tile, 0, 0, left, width)
        draw_half(tile, 0, width, right, width)

    # Orientation
    if orientation == "horizontal":
        tile = pygame.transform.rotate(tile, 90)

    # Display
    screen.blit(tile, (x, y))