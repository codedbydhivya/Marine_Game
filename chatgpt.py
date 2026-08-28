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

bgfront = pygame.image.load("frontbg.jpeg").convert_alpha()
bgfronttransform = pygame.transform.scale(bgfront,(x_axis,y_axis))
bgfrontrect = bgfronttransform.get_rect(topleft=(0,0))

frontfont = pygame.font.Font(None,60)
frontfontrender = frontfont.render("Welcome",True,"orange")

frontfont1 = pygame.font.Font(None,60)
frontfont1render = frontfont1.render("Start Game",True,"orange")

bggame = pygame.image.load("background.jpg").convert_alpha()
bggametransform = pygame.transform.scale(bggame,(x_axis,y_axis))
bggamerect = bggametransform.get_rect(topleft=(0,0))

bubble = pygame.image.load("bubble.png").convert_alpha()
bubbletransform = pygame.transform.scale(bubble,(20,20))

player = pygame.image.load("fish.png").convert_alpha()
playertransform = pygame.transform.scale(player,(30,30))

sfont = pygame.font.Font(None,40)

for i in range(20):
    xpos.append(random.randint(0,x_axis-30))
    ypos.append(random.randint(700,800))
    speed.append(random.randint(1,5))

for i in range(10):
    px = random.randint(0,x_axis-30)
    py = random.randint(770,800)

    playerxpos.append(px)
    playerypos.append(py)
    playerspeed.append(random.randint(1,5))

    r = playertransform.get_rect(bottomright=(px,py))
    rect.append(r)

    playerimage.append(playertransform.copy())

while True:

    current_time = pygame.time.get_ticks()
    elapsed_time = current_time - start_time

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.MOUSEBUTTONDOWN:

            mx,my = pygame.mouse.get_pos()

            # START BUTTON
            if not game_page:
                if (263 <= mx <= 499) and (456 <= my <= 536):
                    game_page = True

            # FISH CLICK
            if game_page:
                for i in range(10):
                    if rect[i].collidepoint(mx,my):
                        score += 1
                        playerimage[i].set_alpha(0)

    if game_page:

        screen.blit(bggametransform,bggamerect)

        sfontrender = sfont.render("SCORE: "+str(score),True,"black")
        screen.blit(sfontrender,(650,30))

        # BUBBLE MOVEMENT
        for i in range(20):

            ypos[i] -= speed[i]

            if ypos[i] < 0:
                ypos[i] = 800
                xpos[i] = random.randint(0,x_axis-30)
                speed[i] = random.randint(1,5)

            bubblerect = bubbletransform.get_rect(center=(xpos[i],ypos[i]))
            screen.blit(bubbletransform,bubblerect)

        # FISH MOVEMENT
        for i in range(10):

            playerypos[i] -= playerspeed[i]

            rect[i].bottomright = (playerxpos[i],playerypos[i])

            if playerypos[i] < 0:

                playerimage[i].set_alpha(255)

                playerypos[i] = 800
                playerxpos[i] = random.randint(0,x_axis-30)

                if elapsed_time < 100000:
                    playerspeed[i] = random.randint(1,5)
                elif elapsed_time < 150000:
                    playerspeed[i] = random.randint(3,6)
                elif elapsed_time < 200000:
                    playerspeed[i] = random.randint(4,6)
                elif elapsed_time < 300000:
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