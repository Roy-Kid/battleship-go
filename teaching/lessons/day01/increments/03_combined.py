"""Arrows move, R rotates, +/- scales and Space resets."""
import pygame

from teaching.lessons.day01.solution import ShipSprite
from teaching.window import Window


def main():
    window = Window((800, 600), '03 Combined controls | Arrows · R · +/- · Space', fps=60)
    screen = window.screen
    original = window.image('ship.png')
    sea = pygame.transform.scale(window.image('sea.png'), (800, 600))

    # [Combine A] Position, angle and scale are values remembered between frames.
    # The position gives the image's center, so rotation keeps the center fixed.
    model = ShipSprite(x=400, y=300)
    scale = 2.0

    def frame(events):
        nonlocal model, scale

        # [Combine B] Run once per key press.
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    model.rotate()
                if event.key in (pygame.K_EQUALS, pygame.K_PLUS, pygame.K_KP_PLUS):
                    scale = min(4.0, scale + 0.25)
                if event.key in (pygame.K_MINUS, pygame.K_KP_MINUS):
                    scale = max(0.5, scale - 0.25)
                if event.key == pygame.K_SPACE:
                    model = ShipSprite(x=400, y=300)
                    scale = 2.0

        # [Combine C, optional] Move while each arrow key is held.
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            model.move(-4, 0)
        if keys[pygame.K_RIGHT]:
            model.move(4, 0)
        if keys[pygame.K_UP]:
            model.move(0, -4)
        if keys[pygame.K_DOWN]:
            model.move(0, 4)

        # [Combine D] Transform the original using the updated values.
        width = max(1, int(original.get_width() * scale))
        height = max(1, int(original.get_height() * scale))
        scaled = pygame.transform.scale(original, (width, height))
        picture = pygame.transform.rotate(scaled, model.angle)
        rect = picture.get_rect(center=(model.x, model.y))

        # [Combine E] Draw the sea first, then the ship.
        screen.blit(sea, (0, 0))
        screen.blit(picture, rect)

    window.run(frame)


if __name__ == '__main__':
    main()
