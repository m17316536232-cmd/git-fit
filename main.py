import pygame

pygame.init()
screen = pygame.display.set_mode((800, 600))

is_running = True
while is_running:
    events = pygame.event.get()
    for event in events:
        if event.type == pygame.QUIT:
            is_running = False