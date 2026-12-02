import os
import random
import sys
import pygame

pygame.mixer.pre_init(44100, -16, 1, 512)
pygame.init()

# Windows Settings
WIDTH, HEIGHT = 1920, 1080
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Motivational Toadie")

# Color Fonts
BG_COLOR = (34, 49, 39)
BOX_COLOR = (245, 240, 225)
TEXT_COLOR = (30, 30, 30)
BTN_COLOR = (88, 129, 87)
BTN_HOVER = (115, 165, 114)
BTN_TEXT = (255, 255, 255)

font = pygame.font.SysFont("comicsansms", 32)
btn_font = pygame.font.SysFont("comicsansms", 28, bold=True)

def load_sound(filename, volume=0.3):
    base_dir = os.path.dirname(os.path.abspath(__file__))
    filepath = os.path.join(base_dir,filename)
    try:
        snd = pygame.mixer.Sound(filepath)
        snd.set_volume(volume)
        return snd
    except FileNotFoundError:
        print(f"Warning: '{filename}' not found in script folder!")
        return None

blip_sound = load_sound("sans.mp3", volume = 0.3)
blip_channel = pygame.mixer.Channel(0)
    
def load_sprite(filename, size=(400, 400)):
    base_dir = os.path.dirname(os.path.abspath(__file__))
    filepath = os.path.join(base_dir,filename)
    try:
        img = pygame.image.load(filepath).convert_alpha()
        return pygame.transform.scale(img, size)
    except FileNotFoundError:
        surf = pygame.Surface(size)
        surf.fill((100, 200, 200))
        return surf

def draw_wrapped_text(surface, text, font, color, rect):
    words = text.split(" ")
    lines = []
    current_line = []

    for word in words:
        test_line = " ".join(current_line + [word])
        if font.size(test_line)[0] <=rect.width - 80:
            current_line.append(word)
        else:
            lines.append(" ".join(current_line))
            current_line = [word]
    lines.append(" ".join(current_line))

    total_height = len(lines) * font.get_linesize()
    start_y = rect.centery - total_height // 2

    for i, line in enumerate(lines):
        line_surf = font.render(line, True, color)
        line_rect = line_surf.get_rect(
            centerx=rect.centerx, top=start_y + i * font.get_linesize()
        )
        surface.blit(line_surf, line_rect)

last_quotes = {}

def get_unique_quote(label, responses):
    if len(responses) <= 1:
        return responses[0]
    last_used = last_quotes.get(label)
    choices = [q for q in responses if q != last_used]
    chosen = random.choice(choices)
    last_quotes[label] = chosen
    return chosen

sprites = {
    "neutral": load_sprite("toad_neutral.png"),
    "happy": load_sprite("toad_happy.png"),
    "confused": load_sprite("toad_confused.png"),
    "thinking": load_sprite("toad_thinking.png"),
}

dialogue_stages = {
    "start": [
         {
             "rect": pygame.Rect(WIDTH // 2 - 220, 780, 200, 70),
             "label": "Yes",
             "response": "Alright, what are you struggling with bud?",
             "expression": "happy",
             "next_stage": "struggles",
            },
          {
             "rect": pygame.Rect(WIDTH // 2 + 20, 780, 200, 70),
             "label": "No",
             "response": "Oh alright, see ya around! *Croak.*",
             "expression": "confused",
             "next_stage": "end", 
            },
     ],
     "struggles": [
         {
             "rect": pygame.Rect(WIDTH // 2 - 440, 780, 260, 70),
             "label": "Art Block",
             "responses": [
                 "Draw your enemy pregnant. The world is your oyster.",
                 "Well have you asked it to politely move?",
                 "Have you made a toadsona before? Sounds like a fun exercise!",
             ],
             "expression": "happy",
            "next_stage": "advice_given",
         },
         {
             "rect": pygame.Rect(WIDTH // 2 - 130, 780, 260, 70),
             "label": "Burnout",
             "responses": [
                 "Have you tried photosynthesizing? Take a break and touch some grass girl!",
                 "I'm cold blooded, so I'm an expert at doing nothing to conserve energy, try it sometime girl!",
                 "Log off before I hop on your keyboard and merge all your layers.",
             ],
             "expression": "happy",
             "next_stage": "advice_given",
         },
         {
             "rect": pygame.Rect(WIDTH // 2 + 180, 780, 260, 70),
             "label": "Inspiration",
             "responses": [
                 "A muse can help, for example, there's probably a handsome toad with a sexy hat out there to be your muse, could be anyone really.",
                 "If at first you don't succeed, just flip the canvas horizonatally and pretend the resulting horror was an intentional stylistic choice.",
                 "You are literally tricking rocks with electricity into displaying feelings, give yourself some credit!",
             ],
             "expression": "happy",
             "next_stage": "advice_given",
         },
     ],
     "advice_given": [
         {
             "rect": pygame.Rect(WIDTH // 2 - 470, 780, 560, 70),
             "label": "Not exactly what I was looking for.",
             "response": "Oh, okay then. What else is on your mind?",
             "expression": "confused",
             "next_stage": "struggles",
         },
         {
             "rect": pygame.Rect(WIDTH // 2 + 130, 780, 340, 70),
             "label": "Thanks Toadie!",
             "response": "Glad to help, you got this my goated artist! *Happy croak!*",
             "expression": "happy",
             "next_stage": "end",
         }
     ],
     "end": [
         {
             "rect": pygame.Rect(WIDTH // 2 - 145, 780, 200, 70),
             "label": "Talk Again",
             "response": "*Croak.* Hello fellow artist! I am Motivational Toadie, are you in need of motivation?",
             "expression": "neutral",
             "next_stage": "start",
         }
     ],
}

current_stage = "start"
current_expression = "neutral"
current_text = "*Croak.* Hello fellow artist! I am Motivational Toadie, are you in need of motivation?"

visible_chars = 0.0
last_sound_char = 0
TEXT_SPEED = 45.0
text_box = pygame.Rect(WIDTH // 2 - 700, 560, 1400, 160)

clock = pygame.time.Clock()
running = True

QUIT_COLOR = (165, 65, 65)
QUIT_HOVER = (200, 85, 85)
quit_btn_rect = pygame.Rect(WIDTH - 190, 40, 150, 55)

while running:
    dt = clock.tick(60) / 1000.0
    mouse_pos = pygame.mouse.get_pos()
    active_buttons = dialogue_stages[current_stage]

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if quit_btn_rect.collidepoint(mouse_pos):
                running = False

            elif text_box.collidepoint(mouse_pos) and visible_chars < len(current_text):
                visible_chars = float(len(current_text))
                blip_channel.stop()
            else:
                for btn in active_buttons:
                    if btn["rect"].collidepoint(mouse_pos):
                        if "responses" in btn:
                            current_text = get_unique_quote(
                                btn["label"], btn["responses"]
                            )
                        else:
                            current_text = btn["response"]
                        current_expression = btn["expression"]
                        current_stage = btn["next_stage"]
                        visible_chars = 0.0
                        last_sound_char = 0
                        break
    if visible_chars < len(current_text):
        visible_chars = min(
            float(len(current_text)), visible_chars + TEXT_SPEED * dt
        )
        current_int = int(visible_chars)
        if current_int - last_sound_char >= 2 and current_int <= len(current_text):
            newest_char = current_text[current_int - 1]
            if (
                newest_char != " "
                and blip_sound
                and not blip_channel.get_busy()
            ):
                blip_channel.play(blip_sound)
            last_sound_char = current_int
    else:
        blip_channel.stop()

    screen.fill(BG_COLOR)

    toad_img = sprites[current_expression]
    toad_rect = toad_img.get_rect(center=(WIDTH // 2, 320))
    screen.blit(toad_img, toad_rect)

    text_box = pygame.Rect(WIDTH // 2 - 700, 560, 1400, 160)
    pygame.draw.rect(screen, BOX_COLOR, text_box, border_radius=16)
    pygame.draw.rect(screen, (60, 80, 60), text_box, width=4, border_radius=16)

    displayed_text = current_text[: int(visible_chars)]
    draw_wrapped_text(screen, displayed_text, font, TEXT_COLOR, text_box)

    for btn in active_buttons:
        is_hovered = btn["rect"].collidepoint(mouse_pos)
        color = BTN_HOVER if is_hovered else BTN_COLOR

        pygame.draw.rect(screen, color, btn["rect"], border_radius=12)

        lbl_surface = btn_font.render(btn["label"], True, BTN_TEXT)
        lbl_rect = lbl_surface.get_rect(center=btn["rect"].center)
        screen.blit(lbl_surface, lbl_rect)

    quit_color = (
        QUIT_HOVER if quit_btn_rect.collidepoint(mouse_pos) else QUIT_COLOR
    )
    pygame.draw.rect(screen,quit_color, quit_btn_rect, border_radius=12)
    quit_lbl = btn_font.render("Quit", True, BTN_TEXT)
    screen.blit(quit_lbl, quit_lbl.get_rect(center=quit_btn_rect.center))

    pygame.display.flip()
    clock.tick(30)

pygame.quit()
sys.exit()