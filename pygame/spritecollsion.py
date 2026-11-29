import pygame
import random

pygame.init()
SCREEN_WIDTH,SCREEN_HEIGHT = 500,600
font = pygame.font.SysFont("Times New Roman",72)
movement_speed = 5

bg_img = pygame.transform.scale(pygame.image.load("macch.png"),(SCREEN_WIDTH,SCREEN_HEIGHT))

class Sprite(pygame.sprite.Sprite):
    def __init__(self,color,width,height):
        super().__init__()
        self.image = pygame.Surface([width,height])
        self.image.fill(pygame.Color("aquamarine"))
        pygame.draw.rect(self.image,color,(0,0,width,height))
        self.rect = self.image.get_rect()

    def move(self,x_change,y_change):
        self.rect.x = max(min(self.rect.x-x_change,SCREEN_WIDTH-self.rect.width),0)
        self.rect.y = max(min(self.rect.y-y_change,SCREEN_HEIGHT-self.rect.height),0)

screen = pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))
pygame.display.set_caption("Sprite Collison. Collide to win")
all_sprites = pygame.sprite.Group()
sprite1 = Sprite(pygame.Color("Red"),30,40)
sprite1.rect.x,sprite1.rect.y = random.randint(0,SCREEN_WIDTH-sprite1.rect.width),random.randint(0,SCREEN_HEIGHT-sprite1.rect.height)
all_sprites.add(sprite1)
sprite2 = Sprite(pygame.Color("Blue"),30,30)
sprite2.rect.x,sprite2.rect.y = random.randint(0,SCREEN_WIDTH-sprite2.rect.x),random.randint(0,SCREEN_HEIGHT-sprite2.rect.height)
all_sprites.add(sprite2)

running = True
won = False
clock = pygame.time.Clock()
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_x):
            running = False
    if not won:
        keys = pygame.key.get_pressed()
        x_change = (keys[pygame.K_LEFT]-keys[pygame.K_RIGHT]) *movement_speed
        y_change = (keys[pygame.K_UP]-keys[pygame.K_DOWN]) *movement_speed
        sprite1.move(x_change,y_change)

        if sprite1.rect.colliderect(sprite2):
            all_sprites.remove(sprite2)
            won=True

    screen.blit(bg_img,(0,0))
    all_sprites.draw(screen)

    if won:

      win_txt = font.render("YOU WON!",True,pygame.Color("black"))
      screen.blit(win_txt,((SCREEN_WIDTH-win_txt.get_width())//2,(SCREEN_HEIGHT-win_txt.get_height())//2))
    pygame.display.flip()
    clock.tick(90)
pygame.quit()