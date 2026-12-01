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
    "neutral": load_sprite("toad_neutral.png"),
    "happy": load_sprite("toad_happy.png"),
    "confused": load_sprite("toad_confused.png"),
    "thinking": load_sprite("toad_thinking.png"),
}

current_expression = "neutral"
current+text = "*Croak.* Hello fellow artist! I am Motivational Toadie, are you in need of motivation?"

buttons = [
    {
        "rect": pygame.Rect(40, 410, 160, 45),
        "label": "Yes",
        "response": "Alright, what are you struggling with bud?",
        "expression": "happy",
    },
    {
        "rect": pygame.Rect(220, 410, 160, 45),
        "label": "No",
        "response": "Oh alright, see ya around! *Croak.*"
    },
]

clock = pygame.time.Clock()
running = True

while running:
    mouse_pos = pygame.mouse.get_pos()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            for btn in buttons:
                if btn["rect"].collidepoint(mouse_pos):
                    current_text = btn["response"]
                    current_expression = btn["expression"]
    
    screen.fill(BG_COLOR)

    toad_img = sprites[current_expression]
    toad_rect = toad_img.get_rect(center=(WIDTH // 2, 140))
    screen.blit(toad_img, toad_rect)

    text_box = pygame.Rect(40, 270, 520, 110)
    pygame.draw.rect(screen, BOX_COLOR, text_box, border_radius=12)
    pygame.draw.rect(screen, (60, 80, 60), text_box, width=3, border_radius=12)

    text_surface = font.render(current_text, True, TEXT_COLOR)
    screen.blit(text_surface, (text_box.x + 20, text_box.y + 40))

    for btn in buttons:
        is_hovered = btn["rect"].collidepoint(mouse_pos)
        color = BTN_HOVER if is_hovered else BTN_COLOR

        pygame.draw.rect(screen, color, btn["rect"], border_radius=8)

        lbl_surface = btn_font.render(btn["label"], True, BTN_TEXT)
        lbl_rect = lbl_surface.get_rect(center=btn["rect"].center)
        screen.blit(lbl_surface, lbl_rect)

pygame.display.flip()
clock.tick(60)

me.quit()
exit()z

