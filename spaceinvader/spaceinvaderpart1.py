
import pygame
import random
import math
from pygame import mixer

pygame.init()
screen_width,screen_height = 800,500
screen = pygame.display.set_mode((screen_width,screen_height))

background =pygame.image.load("pygame/spaceinvader/background.png")

mixer.music.load("pygame/spaceinvader/background.wav")
mixer.music.play(-1)

pygame.display.set_caption("Space invader")
pygame.display.set_icon(pygame.image.load("pygame/spaceinvader/ufo.png"))

playerImg = pygame.image.load("pygame/spaceinvader/player.png")
playerX = 400
playerY = 420
playerX_change = 0

enemyImg = []
enemyX,enemyY,enemyX_change,enemyY_change = [],[],[],[]
num_of_enemies = 6

for i in range(num_of_enemies):
    enemyImg.append(pygame.image.load("pygame/spaceinvader/enemy.png"))
    enemyX.append(random.randint(0,700))
    enemyY.append(random.randint(40,150))
    enemyX_change.append(4)
    enemyY_change.append(40)

bulletImg = pygame.image.load("pygame/spaceinvader/bullet.png")
bulletX = 0
bulletY = 380
bullet_XChange = 0
bullet_YChange = 10
bullet_state = "ready"

score_value = 0
font = pygame.font.Font(None,48)
textX = 10
textY = 10
over_font = pygame.font.Font("freesansbold.ttf",60)

def show_score(x,y):
    score = font.render("Score: "+str(score_value),True,pygame.Color("black"))
    screen.blit(score,(x,y))

def game_over_text():
    over_txt = over_font.render("GAME OVER!",True,pygame.Color("black"))
    screen.blit(over_txt,(200,250))

def player(x,y):
    screen.blit(playerImg,(x,y))
def enemy(x,y,i):
    screen.blit(enemyImg[i],(x,y))
def fire_bullet(x,y):
    global bullet_state
    bullet_state = "fire"
    screen.blit(bulletImg,(x+16,y+10)) 
def isCollsion(enemyX,enemyY,bulletX,bulletY):
    distance = math.sqrt(math.pow(enemyX-bulletX,2)+math.pow(enemyY-bulletY,2))
    if distance < 27:
        return True
    else:
        return False

running = True
while running:
    screen.fill((0,0,0))
    screen.blit(background,(0,0))
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_LEFT,pygame.K_a):
                playerX_change = -5
            if event.key in (pygame.K_RIGHT,pygame.K_d):
                playerX_change = 5
            if event.key == pygame.K_SPACE:
                if bullet_state == "ready":
                   bulletSound = mixer.Sound("pygame/spaceinvader/laser.wav")
                   bulletSound.play()
                   bulletX = playerX
                   fire_bullet(bulletX,bulletY) 
        if event.type == pygame.KEYUP:
            if event.key in (pygame.K_LEFT,pygame.K_a) or event.key in (pygame.K_RIGHT,pygame.K_d):
                playerX_change = 0 

    playerX += playerX_change
    if playerX <= 0:
        playerX=0
    elif playerX >= 736:
        playerX=736

    for i in range(num_of_enemies):
        if enemyY[i] > 340:
            for j in range(num_of_enemies):
                enemyY[j] = 2000
            game_over_text()
            break

        enemyX[i] += enemyX_change[i]  
        if enemyX[i] <= 0:
            enemyX_change[i] = 4
            enemyY[i] += enemyY_change[i]
        elif enemyX[i] >= 736:
            enemyX_change[i] = -4
            enemyY[i] += enemyY_change[i]

        collison = isCollsion(enemyX[i],enemyY[i],bulletX,bulletY)
        if collison:
            explosionSound = mixer.Sound("pygame/spaceinvader/explosion.wav")
            explosionSound.play()
            bulletY = 380
            bullet_state = "ready"
            score_value += 1
            enemyX[i] = random.randint(0,736)
            enemyY[i] = random.randint(50,150)

        enemy(enemyX[i],enemyY[i],i)

    if bulletY <= 0:
        bulletY=380
        bullet_state = "ready"

    if bullet_state == "fire":
        fire_bullet(bulletX,bulletY)
        bulletY -= bullet_YChange

    player(playerX,playerY)
    show_score(textX,textY)
    pygame.display.update()

