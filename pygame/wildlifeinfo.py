import pygame
pygame.init()
screen = pygame.display.set_mode((500,500))

background = pygame.transform.scale(pygame.image.load("background.png").convert(),(500,500))

tiger = pygame.transform.scale(pygame.image.load("tiger.png").convert_alpha(),(200,200))

tiger_rect = tiger.get_rect(center=(500//2,500//2))

heading_font = pygame.font.Font(None,40)
fact_font = pygame.font.Font(None,22)

heading_text = heading_font.render("Tiger",True,pygame.Color("blue"))

heading_rect = heading_text.get_rect(center=(500//2,20))

fact_text = fact_font.render("Tiger is a predator who is a carnivore and eats animals.",True,pygame.Color("crimson"))

fact_rect = fact_text.get_rect(center=(500//2,400))

pygame.display.set_caption("Wildlife Information Display")

close = False
while not close:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            close = True

    screen.blit(background,(0,0))
    screen.blit(tiger,tiger_rect)
    screen.blit(heading_text,heading_rect)
    screen.blit(fact_text,fact_rect)

    pygame.display.flip()
pygame.quit()

