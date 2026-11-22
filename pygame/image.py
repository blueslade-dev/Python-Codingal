import pygame

pygame.init()

screen_height, screen_width = 500,600

display_surface = pygame.display.set_mode((screen_height,screen_width))

pygame.display.set_caption("Adding content....")

background_image = pygame.transform.scale(
    pygame.image.load("Google.png").convert(),(screen_height,screen_width)
)

main_image = pygame.transform.scale(
    pygame.image.load("macch.png").convert_alpha(),(300,300)
)

macch_rect= main_image.get_rect(center=(300,300))
display_surface.blit(main_image,macch_rect)