import pygame
from pathlib import Path
from gui.colors import WARM_GOLD

IMAGE_PATH = Path(__file__).resolve().parent.parent / "assets" / "layers.svg"

image = pygame.image.load(str(IMAGE_PATH))

image = pygame.transform.smoothscale(image, (100, 65))

def draw_boneyard(screen, x, y, count):

    screen.blit(image, (x, y))

    font = pygame.font.SysFont("Arial", 28, bold=True)

    text = font.render(str(count), True, WARM_GOLD)

    screen.blit(text, (x + 110, y + 20))