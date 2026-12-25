import pygame
from pygame.time import Clock

pygame.init()
pygame.display.set_caption("Git Fit")
screen = pygame.display.set_mode((960, 640  ))
clock = pygame.time.Clock()

is_running = True
while is_running:
    events = pygame.event.get()
    for event in events:
        if event.type == pygame.QUIT:
            is_running = False

    screen.fill((8, 12, 28))
    pygame.display.flip()
    clock.tick(60)

pygame.quit()