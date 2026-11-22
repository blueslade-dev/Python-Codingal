import pygame

pygame.init()

window = pygame.display.set_mode((300,400))
window.fill((250,50,250))

pygame.draw.circle(window,(100,200,0),(100,100),50)
pygame.draw.circle(window,(50,50,50),(200,200),50,4)
pygame.display.update()

done = False
while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
