import pygame,random

pygame.init()

screen_width,screen_height = 700,700
screen = pygame.display.set_mode((screen_width,screen_height))
#background colors
WHITE = pygame.Color("white")
BLUE = pygame.Color("blue")
GREEN = pygame.Color("green")
PURPLE = pygame.Color("purple")
bg_colors = [WHITE,BLUE,GREEN,PURPLE]
current_BgColor = WHITE

x,y = 350,350
boundary_hit = False
speed = 5

#sprite colors
RED = pygame.Color("red")
LIGHTBLUE = pygame.Color("lightblue")
ORANGE = pygame.Color("orange")
BROWN = pygame.Color("brown")
sprite_colors = [RED,LIGHTBLUE,ORANGE,BROWN]
current_SpriteColor = RED

sprite_width,sprite_height = 30,30
running = True
clock = pygame.time.Clock()

prevBgColor = current_BgColor
prevSpriteColor = current_SpriteColor

def check_boundary_hit():    
    global current_SpriteColor,boundary_hit,current_BgColor
    at_left = x<=0
    at_right = x>=screen_width-sprite_height
    at_top = y<=0
    at_bottom = y>=screen_height-sprite_height
    at_boundary = at_bottom or at_left or at_right or at_top
    if at_boundary and not boundary_hit:
        current_BgColor = random.choice([c for c in bg_colors if c != current_BgColor])
        current_SpriteColor = random.choice([c for c in sprite_colors if c != current_SpriteColor])
        boundary_hit = True
    elif not at_boundary:
        boundary_hit = False
    return boundary_hit


while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False   

    pressed = pygame.key.get_pressed()    
    
    if pressed[pygame.K_LEFT]:
        x-=speed
    if pressed[pygame.K_RIGHT]:
        x+=speed
    if pressed[pygame.K_UP]:
        y-=speed
    if pressed[pygame.K_DOWN]:
        y+=speed

    x = min(max(0,x),screen_width-sprite_width)
    y = min(max(0,y),screen_height-sprite_height)    
    
    if x == 0:
        check_boundary_hit()       
    elif x == screen_width - sprite_width:
        check_boundary_hit()        
    elif y == screen_height - sprite_height:
        check_boundary_hit()
    elif y == 0:
        check_boundary_hit()
    else:
        check_boundary_hit()
   

    sprite_rect = pygame.Rect(x,y,sprite_width,sprite_height)
    bg_rect = pygame.Rect(0,0,screen_width,screen_height)      
    
    pygame.draw.rect(screen,current_BgColor,bg_rect)
    pygame.draw.rect(screen,current_SpriteColor,sprite_rect)
    clock.tick(60)

    pygame.display.flip()

pygame.quit()