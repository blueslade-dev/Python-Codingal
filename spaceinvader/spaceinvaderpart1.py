import pygame
import random
import math
from pygame import mixer

pygame.init()
screen_width,screen_height = 600,900
screen = pygame.display.set_mode((screen_width,screen_height))

background =pygame.image.load("background.png")

mixer.music.load("background.wav")
mixer.music.play(-1)

pygame.display.set_caption("Space invader")
pygame.display.set_icon(pygame.image.load("ufo.png"))

playerImg = pygame.image.load("player.png")
playerX = 400
playerY = 420
playerX_change = 0

enemyImg = []
enemyX,enemyY,enemyX_change,enemyY_change = [],[],[],[]
num_of_enemies = 6

for i in range(num_of_enemies):
    enemyImg.append(pygame.image.load("enemy.png"))
    enemyX.append(random.randint(0,700))
    enemyY.append(random.randint(40,500))
    enemyX_change.append(4)
    enemyY_change.append(40)

bulletImg = pygame.image.load("bullet.png")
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
    screen.blit(over_txt,(200,))
    
