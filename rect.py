import pygame

pygame.init()

screen = pygame.display.set_mode((600,700))
done = False
while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()

    pygame.draw.rect(screen,(255,85,100),pygame.Rect(25,30,100,68))
    pygame.display.flip()
   