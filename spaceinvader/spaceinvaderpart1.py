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
life_img = pygame.transform.scale(player_img, (30, 30))
player_x = 400
player_y = 420
player_x_change = 0
player_y_change = 0
player_speed = 5

lives = 3
level = 1
level_up_timer = 0

enemy_img = []
enemy_x = []
enemy_y = []
enemy_x_change = []
enemy_y_change = []
enemy_speed = 4
num_of_enemies = 7

for i in range(num_of_enemies):
    enemy_img.append(pygame.image.load("pygame/spaceinvader/enemy.png"))
    enemy_x.append(random.randint(0, 736))
    enemy_y.append(random.randint(40, 150))
    enemy_x_change.append(enemy_speed)
    enemy_y_change.append(40)

bullet_img = pygame.image.load("pygame/spaceinvader/bullet.png")
bullet_x = 0
bullet_y = 380
bullet_y_change = 10
bullet_state = "ready"

score_value = 0
font = pygame.font.Font(None, 42)
over_font = pygame.font.Font("freesansbold.ttf", 60)


def show_hud():
    score = font.render("Score: " + str(score_value), True, pygame.Color("black"))
    level_txt = font.render("Level: " + str(level), True, pygame.Color("black"))
    screen.blit(score, (10, 10))
    screen.blit(level_txt, (10, 45))

    for i in range(lives):
        screen.blit(life_img, (screen_width - 40 - (i * 35), 10))


def show_level_up():
    txt = over_font.render("LEVEL " + str(level) + "!", True, pygame.Color("black"))
    screen.blit(txt, (260, 210))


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
game_over = False

while running:
    screen.fill((0, 0, 0))
    screen.blit(background, (0, 0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if not game_over:
            if event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_LEFT, pygame.K_a):
                    player_x_change = -player_speed
                elif event.key in (pygame.K_RIGHT, pygame.K_d):
                    player_x_change = player_speed
                elif event.key in (pygame.K_UP, pygame.K_w):
                    player_y_change = -player_speed
                elif event.key in (pygame.K_DOWN, pygame.K_s):
                    player_y_change = player_speed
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

    if not game_over:
        player_x += player_x_change
        player_y += player_y_change
        player_x = max(0, min(player_x, 736))
        player_y = max(0, min(player_y, 436))

        for i in range(num_of_enemies):
            enemy_x[i] += enemy_x_change[i]
            if enemy_x[i] <= 0:
                enemy_x_change[i] = enemy_speed
                enemy_y[i] += enemy_y_change[i]
            elif enemy_x[i] >= 736:
                enemy_x_change[i] = -enemy_speed
                enemy_y[i] += enemy_y_change[i]

            player_hit = is_collision(enemy_x[i], enemy_y[i], player_x, player_y)
            reached_bottom = enemy_y[i] > 420

            if player_hit or reached_bottom:
                explosion_sound = mixer.Sound("pygame/spaceinvader/explosion.wav")
                explosion_sound.play()
                lives -= 1
                enemy_x[i] = random.randint(0, 736)
                enemy_y[i] = random.randint(40, 150)

                if lives <= 0:
                    game_over = True
                    for j in range(num_of_enemies):
                        enemy_y[j] = 2000
                    break

            bullet_hit = is_collision(enemy_x[i], enemy_y[i], bullet_x, bullet_y)
            if bullet_hit and bullet_state == "fire":
                explosion_sound = mixer.Sound("pygame/spaceinvader/explosion.wav")
                explosion_sound.play()
                bullet_y = player_y
                bullet_state = "ready"
                score_value += 1
                enemy_x[i] = random.randint(0, 736)
                enemy_y[i] = random.randint(40, 150)

                if score_value % 5 == 0:
                    level += 1
                    level_up_timer = 60
                    player_speed += 1
                    bullet_y_change += 2
                    enemy_speed += 1
                    for j in range(num_of_enemies):
                        if enemy_x_change[j] > 0:
                            enemy_x_change[j] = enemy_speed
                        else:
                            enemy_x_change[j] = -enemy_speed

            draw_enemy(enemy_x[i], enemy_y[i], i)

        if bullet_y <= 0:
            bullet_y = player_y
            bullet_state = "ready"

        if bullet_state == "fire":
            fire_bullet(bullet_x, bullet_y)
            bullet_y -= bullet_y_change

        draw_player(player_x, player_y)

        if level_up_timer > 0:
            show_level_up()
            level_up_timer -= 1
    else:
        game_over_text()

    show_hud()
    pygame.display.update()
