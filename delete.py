import pygame
import sys
import random

pygame.init()

x_axis = 800
y_axis = 800

xpos = []
ypos = []
speed = []

game_page = False

playerxpos = []
playerypos = []
playerspeed = []
rect = []
playerimage = []

score = 0
start_time = pygame.time.get_ticks()

screen = pygame.display.set_mode((x_axis,y_axis))
pygame.display.set_caption("MARINE")
clock = pygame.time.Clock()

# FRONT PAGE
bgfront = pygame.image.load("frontbg.jpeg").convert_alpha()
bgfronttransform = pygame.transform.scale(bgfront,(x_axis,y_axis))
bgfrontrect = bgfronttransform.get_rect(topleft=(0,0))

frontfont = pygame.font.Font(None,60)
frontfontrender = frontfont.render("Welcome",True,"orange")

frontfont1 = pygame.font.Font(None,60)
frontfont1render = frontfont1.render("Start Game",True,"orange")

# GAME BACKGROUND
bggame = pygame.image.load("background.jpg").convert_alpha()
bggametransform = pygame.transform.scale(bggame,(x_axis,y_axis))
bggamerect = bggametransform.get_rect(topleft=(0,0))

# BUBBLE
bubble = pygame.image.load("bubble.png").convert_alpha()
bubbletransform = pygame.transform.scale(bubble,(20,20))

# SEA CREATURE IMAGES
player1 = pygame.image.load("fish.png")
player2 = pygame.image.load("fish2.png")
player3 = pygame.image.load("jellyfish.png")
player4 = pygame.image.load("seahorse.png")
player5 = pygame.image.load("starfish.png")

player1transform = pygame.transform.scale(player1,(30,30))
player2transform = pygame.transform.scale(player2,(40,40))
player3transform = pygame.transform.scale(player3,(50,50))
player4transform = pygame.transform.scale(player4,(40,50))
player5transform = pygame.transform.scale(player5,(40,40))

heros = [player1transform,player2transform,player3transform,player4transform,player5transform]

# SCORE FONT
sfont = pygame.font.Font(None,40)

# BUBBLE CREATION
for i in range(20):
    xpos.append(random.randint(0,x_axis-30))
    ypos.append(random.randint(700,800))
    speed.append(random.randint(1,5))

# CREATURE SPAWNING
for hero in heros:
    for i in range(2):

        px = random.randint(0,x_axis-30)
        py = random.randint(770,800)

        playerxpos.append(px)
        playerypos.append(py)
        playerspeed.append(random.randint(1,5))

        r = hero.get_rect(bottomright=(px,py))
        rect.append(r)

        playerimage.append(hero.copy())

while True:

    current_time = pygame.time.get_ticks()

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        mx,my = pygame.mouse.get_pos()

        if event.type == pygame.MOUSEBUTTONDOWN:

            if not game_page:
                if (263 <= mx <= 499) and (456 <= my <= 536):
                    game_page = True

            else:
                for i in range(len(playerimage)):
                    if rect[i].collidepoint(mx,my):
                        score += 1
                        playerimage[i].set_alpha(0)

    if game_page:

        screen.blit(bggametransform,bggamerect)

        sfontrender = sfont.render("SCORE: "+str(score),True,"black")
        screen.blit(sfontrender,(650,30))

        # BUBBLES
        for i in range(20):

            ypos[i] -= speed[i]

            if ypos[i] < 0:
                ypos[i] = 800
                xpos[i] = random.randint(0,x_axis-30)
                speed[i] = random.randint(1,5)

            bubblerect = bubbletransform.get_rect(center=(xpos[i],ypos[i]))
            screen.blit(bubbletransform,bubblerect)

        # CREATURE MOVEMENT
        for i in range(len(playerimage)):

            playerypos[i] -= playerspeed[i]

            rect[i].bottomright = (playerxpos[i],playerypos[i])

            if playerypos[i] < 0:

                playerimage[i].set_alpha(255)

                playerypos[i] = 800
                playerxpos[i] = random.randint(0,x_axis-30)

                elapsed = current_time - start_time

                if elapsed < 100000:
                    playerspeed[i] = random.randint(1,5)
                elif elapsed < 150000:
                    playerspeed[i] = random.randint(3,6)
                elif elapsed < 200000:
                    playerspeed[i] = random.randint(4,6)
                elif elapsed < 300000:
                    playerspeed[i] = random.randint(5,8)
                else:
                    playerspeed[i] = random.randint(7,9)

            screen.blit(playerimage[i],rect[i])

    else:

        screen.blit(bgfronttransform,bgfrontrect)
        screen.blit(frontfontrender,(310,350))
        screen.blit(frontfont1render,(290,400))

        pygame.draw.circle(screen,"light pink",(400,500),40)
        pygame.draw.circle(screen,"grey",(400,500),20)

    pygame.display.update()
    clock.tick(60)
