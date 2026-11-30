import pygame

pygame.init()

#Fesnter
resolution = (1024, 768)
screen = pygame.display.set_mode(resolution)

#Player
player = pygame.Rect(20, 20, 100, 100)

#Game Loop
while True:
    #Event Handler
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
            #Frame zeichnen (ränder)