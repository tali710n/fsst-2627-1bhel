import pygame

pygame.init()

#Fesnter
resolution = (1024, 768)
screen = pygame.display.set_mode(resolution)

#Player

#Game Loop
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()