"""Arrows move, R rotates, +/- scales and Space resets."""
import pygame


# Teacher supplied. Locate the shared course code when running this file directly.
if not __package__:
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[4]))

from teaching.window import Window


def main():
    window = Window((800, 600), '03 Combined controls | Arrows · R · +/- · Space', fps=60)
    screen = window.screen
    original = window.image('ship.png')
    sea = pygame.transform.scale(window.image('sea.png'), (800, 600))

    # [Combine A] Position, angle and scale are values remembered between frames.
    # The position gives the image's center, so rotation keeps the center fixed.
    x, y = 400, 300
    angle = 0
    scale = 2.0

    def frame(events):
        nonlocal x, y, angle, scale

        # [Combine B] Run once per key press.
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    angle = (angle + 90) % 360
                if event.key in (pygame.K_EQUALS, pygame.K_PLUS, pygame.K_KP_PLUS):
                    scale = min(4.0, scale + 0.25)
                if event.key in (pygame.K_MINUS, pygame.K_KP_MINUS):
                    scale = max(0.5, scale - 0.25)
                if event.key == pygame.K_SPACE:
                    x, y, angle, scale = 400, 300, 0, 2.0

        # [Combine C, optional] Move while each arrow key is held.
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            x -= 4
        if keys[pygame.K_RIGHT]:
            x += 4
        if keys[pygame.K_UP]:
            y -= 4
        if keys[pygame.K_DOWN]:
            y += 4

        # [Combine D] Transform the original using the updated values.
        width = max(1, int(original.get_width() * scale))
        height = max(1, int(original.get_height() * scale))
        scaled = pygame.transform.scale(original, (width, height))
        picture = pygame.transform.rotate(scaled, angle)
        rect = picture.get_rect(center=(x, y))

        # [Combine E] Draw the sea first, then the ship.
        screen.blit(sea, (0, 0))
        screen.blit(picture, rect)

    window.run(frame)


if __name__ == '__main__':
    main()
