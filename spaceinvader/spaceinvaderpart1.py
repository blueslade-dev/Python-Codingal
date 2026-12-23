import pygame
import random
import math
from pygame import mixer

pygame.init()

screen_width, screen_height = 800, 500
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Space Invader")
pygame.display.set_icon(pygame.image.load("pygame/spaceinvader/ufo.png"))

background = pygame.image.load("pygame/spaceinvader/background.png")
mixer.music.load("pygame/spaceinvader/background.wav")
mixer.music.play(-1)

player_img = pygame.image.load("pygame/spaceinvader/player.png")
player_x = 400
player_y = 420
player_x_change = 0
player_y_change = 0

enemy_img = []
enemy_x = []
enemy_y = []
enemy_x_change = []
enemy_y_change = []
num_of_enemies = 7

for i in range(num_of_enemies):
    enemy_img.append(pygame.image.load("pygame/spaceinvader/enemy.png"))
    enemy_x.append(random.randint(0, 736))
    enemy_y.append(random.randint(40, 150))
    enemy_x_change.append(4)
    enemy_y_change.append(40)

bullet_img = pygame.image.load("pygame/spaceinvader/bullet.png")
bullet_x = 0
bullet_y = 380
bullet_y_change = 10
bullet_state = "ready"

score_value = 0
font = pygame.font.Font(None, 48)
over_font = pygame.font.Font("freesansbold.ttf", 60)


def show_score(x, y):
    score = font.render("Score: " + str(score_value), True, pygame.Color("black"))
    screen.blit(score, (x, y))


def game_over_text():
    over_txt = over_font.render("GAME OVER!", True, pygame.Color("black"))
    screen.blit(over_txt, (200, 250))


def draw_player(x, y):
    screen.blit(player_img, (x, y))


def draw_enemy(x, y, i):
    screen.blit(enemy_img[i], (x, y))


def fire_bullet(x, y):
    global bullet_state
    bullet_state = "fire"
    screen.blit(bullet_img, (x + 16, y + 10))


def is_collision(x1, y1, x2, y2):
    distance = math.sqrt((x1 - x2) ** 2 + (y1 - y2) ** 2)
    return distance < 35


running = True
while running:
    screen.fill((0, 0, 0))
    screen.blit(background, (0, 0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_LEFT, pygame.K_a):
                player_x_change = -5
            elif event.key in (pygame.K_RIGHT, pygame.K_d):
                player_x_change = 5
            elif event.key in (pygame.K_UP, pygame.K_w):
                player_y_change = -5
            elif event.key in (pygame.K_DOWN, pygame.K_s):
                player_y_change = 5
            elif event.key == pygame.K_SPACE and bullet_state == "ready":
                bullet_sound = mixer.Sound("pygame/spaceinvader/laser.wav")
                bullet_sound.play()
                bullet_x = player_x
                bullet_y = player_y
                fire_bullet(bullet_x, bullet_y)

        if event.type == pygame.KEYUP:
            if event.key in (pygame.K_LEFT, pygame.K_a, pygame.K_RIGHT, pygame.K_d):
                player_x_change = 0
            if event.key in (pygame.K_UP, pygame.K_w, pygame.K_DOWN, pygame.K_s):
                player_y_change = 0

    player_x += player_x_change
    player_y += player_y_change
    player_x = max(0, min(player_x, 736))
    player_y = max(0, min(player_y, 436))

    for i in range(num_of_enemies):
        if enemy_y[i] > 420:
            for j in range(num_of_enemies):
                enemy_y[j] = 2000
            game_over_text()
            break

        enemy_x[i] += enemy_x_change[i]
        if enemy_x[i] <= 0:
            enemy_x_change[i] = 4
            enemy_y[i] += enemy_y_change[i]
        elif enemy_x[i] >= 736:
            enemy_x_change[i] = -4
            enemy_y[i] += enemy_y_change[i]

        player_hit = is_collision(enemy_x[i], enemy_y[i], player_x, player_y)
        bullet_hit = is_collision(enemy_x[i], enemy_y[i], bullet_x, bullet_y)

        if player_hit or bullet_hit:
            explosion_sound = mixer.Sound("pygame/spaceinvader/explosion.wav")
            explosion_sound.play()
            if bullet_hit:
                bullet_y = player_y
                bullet_state = "ready"
            score_value += 1
            enemy_x[i] = random.randint(0, 736)
            enemy_y[i] = random.randint(40, 150)

        draw_enemy(enemy_x[i], enemy_y[i], i)

    if bullet_y <= 0:
        bullet_y = player_y
        bullet_state = "ready"

    if bullet_state == "fire":
        fire_bullet(bullet_x, bullet_y)
        bullet_y -= bullet_y_change

    draw_player(player_x, player_y)
    show_score(10, 10)
    pygame.display.update()
