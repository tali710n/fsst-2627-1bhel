import pygame

pygame.init()

#Fenster
resolution = (1024, 768)
screen = pygame.display.set_mode(resolution)

#Player
player = pygame.Rect(20, 20, 100, 100)

#Game Loop
while True:
    #Event Handler
    events = pygame.event.get()
    for event in events:
            if event.type == 256:
                  exit()
    #Frame zeichnen (ränder)