import os
import sys
import pygame

pygame.init()

# Windows Settings
WIDTH, HEIGHT = 1920, 1080
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Toad Companion")

# Color Fonts
BG_COLOR = (34, 49, 39)
BOX_COLOR = (245, 240, 225)
TEXT_COLOR = (30, 30, 30)
BTN_COLOR = (88, 129, 87)
BTN_HOVER = (115, 165, 114)
BTN_TEXT = (255, 255, 255)

font = pygame.font.SysFont("comicsansms", 20)
btn_font = pygame.font.SysFont("comicsansms", 18, bold=True)

def load_sprite(, size=(200, 200)):
    base_dir = os.path.dirname(os.path.abspath(__file__))
    filepath = os.path.join(base_dir, )
    try:
        img = pygame.image.load(filepath).convert_alpha()
        return pygame.transform.scale(img, size)
    except FileNotFoundError:
        surf = pygame.Surface(size)
        surf.fill((100, 200, 200))
        return surf

sprites = {
    "happy": load_sprite(""),
    "confused": load_sprite(""),
    "thinking": load_sprite(""),
}


# 2. State and dialogue data

# Define buttons: (rect, label, toad response, new expression)

# 3. Main Game Loop

# Drawing

# 1. Draw the toad sprite

# 2. Draw the dialogue text box

# Render Dialogue Text

# 3. Draw Interactive Buttons

