import pygame
from settings import WIDTH, HEIGHT, FPS, TITLE
from game import Game
from renderer import Renderer


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption(TITLE)
    clock = pygame.time.Clock()

    game = Game()
    renderer = Renderer(screen)
    running = True

    while running:
        dt = clock.tick(FPS) / 1000

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                game.handle_keydown(event.key)

        keys = pygame.key.get_pressed()
        game.update(dt, keys)
        renderer.draw(game)

    pygame.quit()




main()