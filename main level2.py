import pygame
import sys
import random
pygame.init()
pygame.mixer.init()

popsound = pygame.mixer.Sound("pop sound.mp3")

x_axis=800
y_axis=800
xpos =[]
ypos=[]
speed = []

hero = []

game_page = False
playerxpos =[]
playerypos =[]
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
bggamerect = bggametransform.get_rect(topleft = (0,0))

bubble = pygame.image.load("bubble.png").convert_alpha()
bubbletransform = pygame.transform.scale(bubble,(20,20))
bubblerect= bubbletransform.get_rect(center=(300,800,))

player1 = pygame.image.load("fish.png")
player1transform = pygame.transform.scale(player1,(30,30))
player1rect = player1transform.get_rect(bottomright = (200,800))

player2 = pygame.image.load("fish2.png")
player2transform = pygame.transform.scale(player2,(30,30))
player2rect = player2transform.get_rect(bottomright = (200,800))

player3 = pygame.image.load("jellyfish.png")
player3transform = pygame.transform.scale(player3,(30,30))
player3rect = player3transform.get_rect(bottomright = (400,800))

player4 = pygame.image.load("seahorse.png")
player4transform = pygame.transform.scale(player4,(30,30))
player4rect = player4transform.get_rect(bottomright = (600,800))

player5 = pygame.image.load("starfish.png")
player5transform = pygame.transform.scale(player5,(30,30))
player5rect = player5transform.get_rect(bottomright = (700,800))

sfont = pygame.font.Font(None,40)
sfontrender = sfont.render("SCORE: "+str(score),True,"Black")

heros = [player1transform,player2transform,player3transform,player4transform,player5transform]

for no in range(20):
        xpos.append(random.randint(0,x_axis-30))
        ypos.append(random.randint(700,800))
        speed.append(random.randint(1,5))

for j in heros:
    for no in range(2):
        playerxpos.append(random.randint(0,x_axis-30))
        playerypos.append(random.randint(770,800))
        playerspeed.append(random.randint(1,5))
        temprect = j.get_rect(bottomright = (200,860))
        rect.append(temprect)
        playerimage .append(j.copy())
   

while True:
    current_time  = pygame.time.get_ticks()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        mos_pos = pygame.mouse.get_pos()
        x,y = mos_pos
        if event.type == pygame.MOUSEBUTTONDOWN:
            if ((x >= 263 and  y >= 456) and (x <= 499 and y <=536)):
                game_page = True

        mouse_pos = pygame.mouse.get_pos()
        mx,my = mouse_pos
        for i in range(len(playerimage)):
                if rect[i].collidepoint(mx,my):
                    if event.type == pygame.MOUSEBUTTONDOWN:
                        popsound.play()
                        score += 1
                        sfontrender = sfont.render("SCORE: "+str(score),True,"Black")
                        playerimage[i].set_alpha(0)
            
    if (game_page):
        screen.blit(bggametransform,bggamerect)
        screen.blit(sfontrender,(650,30))
        for i in range(20):
            ypos[i] -= speed[i]
            bubblerect.center =(xpos[i],ypos[i])
            if ypos[i] <0:
                ypos[i]=800
                xpos[i]=random.randint(0,x_axis-30)
                speed[i] = random.randint(1,5)
            screen.blit(bubbletransform,bubblerect)
        for i in range(len(playerimage)):
                playerypos[i] -= playerspeed[i]
                rect[i].bottomright = (playerxpos[i],playerypos[i])
                if playerypos[i] <0:
                    playerimage[i].set_alpha(255)
                    playerypos[i] = 800
                    playerxpos[i] = random.randint(0,x_axis-30)
                    if(current_time - start_time) <= 100000:
                        playerspeed[i] = random.randint(1,5) 
                    elif (current_time - start_time) < 150000:
                        playerspeed[i] = random.randint(3,6)
                    elif (current_time - start_time) <= 300000:
                        playerspeed[i] = random.randint(4,6)
                    else :
                        playerspeed[i] = random.randint(5,8)
                
                screen.blit(playerimage[i],rect[i])

    else:
        screen.blit(bgfronttransform,bgfrontrect)
        screen.blit(frontfontrender,(310,350))
        screen.blit(frontfont1render,(290,400))

        pygame.draw.circle(screen,"light pink",(400,500),40)
        pygame.draw.circle(screen,"grey",(400,500),20)


    pygame.display.update()
    clock.tick(60)
    