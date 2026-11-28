import pygame
import random

pygame.init()

SPRITE_COLOR_CHANGE_EVENT = pygame.USEREVENT + 1
BACKGROUND_COLOR_EVENT_CHANGE = pygame.USEREVENT + 2
SCREEN_WIDTH = 500
SCREEN_HEIGHT = 600

#Background colors
BLUE = pygame.Color("blue")
GREEN = pygame.Color("green")
RED = pygame.Color("red")
WHITE = pygame.Color("white")

#Sprite colors
YELLOW = pygame.Color("yellow")
ORANGE = pygame.Color("orange")
PURPLE = pygame.Color("purple")

class Sprite(pygame.sprite.Sprite):

    def __init__(self,color,height,width):
        super().__init__()

        self.image = pygame.Surface([width,height])
        self.image.fill(color)
        self.rect = self.image.get_rect()
        self.velocity = [random.choice([-1,1]),random.choice([-1,1])]

    def update(self):
        boundary_hit = False
        if self.rect.left <= 0 or self.rect.right >= SCREEN_WIDTH:            
            self.velocity[0] = -self.velocity[0]
            boundary_hit = True

        if self.rect.top <= 0 or self.rect.bottom >= SCREEN_HEIGHT:
            self.velocity[1] = -self.velocity[1]
            boundary_hit = True

        if boundary_hit:
           pygame.event.post(pygame.event.Event(SPRITE_COLOR_CHANGE_EVENT))
           pygame.event.post(pygame.event.Event(BACKGROUND_COLOR_EVENT_CHANGE))

    def change_color(self):
        self.image.fill(random.choice([YELLOW,ORANGE,PURPLE]))

def change_background_color():
    global bg_color
    bg_color = random.choice([BLUE,GREEN,RED,WHITE])

all_sprites_list = pygame.sprite.Group()
sp1 = Sprite(pygame.Color("lightblue"),20,40)

sp1.rect.x = random.randint(0,SCREEN_WIDTH-20)
sp1.rect.y = random.randint(0,SCREEN_HEIGHT-30)

all_sprites_list.add(sp1)

screen = pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))

pygame.display.set_caption("Boundary Sprite")

bg_color = BLUE

screen.fill(bg_color)

exit = False

clock = pygame.time.Clock()

while not exit:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit = True
        elif event.type == SPRITE_COLOR_CHANGE_EVENT:
            sp1.change_color()
        elif event.type == BACKGROUND_COLOR_EVENT_CHANGE:
            change_background_color()

    all_sprites_list.update()

    screen.fill(bg_color)

    all_sprites_list.draw(screen)

    pygame.display.flip()

    clock.tick(240)

pygame.quit()