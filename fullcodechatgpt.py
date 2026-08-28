import pygame
import sys
import random

pygame.init()
pygame.mixer.init()

WIDTH, HEIGHT = 800, 800
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Marine Pop Deluxe")
clock = pygame.time.Clock()

# SOUND
pop_sound = pygame.mixer.Sound("pop sound.mp3")

# FONTS
big_font = pygame.font.Font(None, 80)
mid_font = pygame.font.Font(None, 50)
small_font = pygame.font.Font(None, 35)

# STATES
MENU = 0
PLAYING = 1
GAME_OVER = 2
state = MENU

# SCORE + LIVES
score = 0
lives = 5

# BUBBLES
bubbles = []
for _ in range(25):
    bubbles.append({
        "x": random.randint(0, WIDTH),
        "y": random.randint(0, HEIGHT),
        "speed": random.randint(1, 3)
    })

# CREATURES
images = [
    pygame.transform.scale(pygame.image.load("fish.png"), (50,50)),
    pygame.transform.scale(pygame.image.load("fish2.png"), (50,50)),
    pygame.transform.scale(pygame.image.load("jellyfish.png"), (50,50)),
    pygame.transform.scale(pygame.image.load("seahorse.png"), (50,50)),
]

creatures = []

def spawn_creatures():
    creatures.clear()
    for img in images:
        for _ in range(2):
            creatures.append({
                "img": img,
                "rect": img.get_rect(center=(random.randint(50,750), HEIGHT)),
                "speed": random.randint(2,4),
                "visible": True,
                "alpha": 255,
                "pop_anim": False
            })

spawn_creatures()

start_time = pygame.time.get_ticks()

def get_speed():
    t = pygame.time.get_ticks() - start_time
    if t < 60000:
        return random.randint(2,4)
    elif t < 120000:
        return random.randint(3,6)
    else:
        return random.randint(5,8)

def reset_game():
    global score, lives, state, start_time
    score = 0
    lives = 5
    start_time = pygame.time.get_ticks()
    spawn_creatures()
    state = PLAYING

# MAIN LOOP
while True:
    screen.fill((180, 230, 255))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if state == MENU:
            if event.type == pygame.MOUSEBUTTONDOWN:
                mx,my = pygame.mouse.get_pos()
                if 300 <= mx <= 500 and 350 <= my <= 420:
                    reset_game()
                if 300 <= mx <= 500 and 450 <= my <= 520:
                    pygame.quit()
                    sys.exit()

        elif state == PLAYING:
            if event.type == pygame.MOUSEBUTTONDOWN:
                mx,my = pygame.mouse.get_pos()

                for c in creatures:
                    if c["rect"].collidepoint(mx,my) and c["visible"]:
                        pop_sound.play()
                        score += 1
                        c["pop_anim"] = True

        elif state == GAME_OVER:
            if event.type == pygame.MOUSEBUTTONDOWN:
                mx,my = pygame.mouse.get_pos()
                if 280 <= mx <= 520 and 500 <= my <= 580:
                    reset_game()

    # 🫧 BUBBLES
    for b in bubbles:
        b["y"] -= b["speed"]
        if b["y"] < 0:
            b["y"] = HEIGHT
            b["x"] = random.randint(0, WIDTH)
        pygame.draw.circle(screen, (255,255,255), (b["x"], b["y"]), 4)

    # 🏠 MENU
    if state == MENU:
        screen.blit(big_font.render("MARINE POP", True, "navy"), (180,150))

        pygame.draw.rect(screen, "white", (300,350,200,70), border_radius=15)
        pygame.draw.rect(screen, "white", (300,450,200,70), border_radius=15)

        screen.blit(mid_font.render("START", True, "black"), (340,365))
        screen.blit(mid_font.render("QUIT", True, "black"), (350,465))

    # 🎮 GAME
    elif state == PLAYING:
        for c in creatures:
            if not c["pop_anim"]:
                c["rect"].y -= c["speed"]

                if c["rect"].y < 0:
                    c["rect"].y = HEIGHT
                    c["rect"].x = random.randint(50,750)
                    c["speed"] = get_speed()
                    lives -= 1
                    if lives <= 0:
                        state = GAME_OVER

            else:
                # ✨ POP ANIMATION
                c["alpha"] -= 15
                if c["alpha"] <= 0:
                    c["alpha"] = 255
                    c["pop_anim"] = False
                    c["rect"].y = HEIGHT
                    c["rect"].x = random.randint(50,750)

            temp = c["img"].copy()
            temp.set_alpha(c["alpha"])
            screen.blit(temp, c["rect"])

        # UI
        screen.blit(small_font.render(f"Score: {score}", True, "black"), (650,20))
        screen.blit(small_font.render(f"Lives: {lives}", True, "red"), (20,20))

    # 💀 GAME OVER
    elif state == GAME_OVER:
        screen.blit(big_font.render("GAME OVER", True, "red"), (180,200))
        screen.blit(mid_font.render(f"Score: {score}", True, "black"), (300,300))

        pygame.draw.rect(screen, "white", (280,500,240,80), border_radius=15)
        screen.blit(mid_font.render("RESTART", True, "black"), (310,520))

    pygame.display.update()
    clock.tick(60)