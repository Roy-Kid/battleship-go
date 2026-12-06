"""Compare the original ship on the left with a transformed ship on the right."""
import pygame

from teaching.lessons.day01.solution import ShipSprite
from teaching.window import Window


def main():
    window = Window((800, 600), '02 Image transforms | Original on left, result on right')
    screen = window.screen
    original = window.image('ship.png')

    # [Focus 1] Keep angle=0 and change width/height. Try 100×100.
    model = ShipSprite(x=600, y=300, width=60, height=300)
    # [Focus 2] Positive angles turn anticlockwise. Try 0, 90, 180, 45 and -90.
    model.angle = 0

    # [Focus 3] Scale the original, then rotate the scaled image.
    scaled = pygame.transform.scale(original, (model.width, model.height))
    picture = pygame.transform.rotate(scaled, model.angle)

    # Teacher supplied. Keep the centers fixed for easy comparison.
    original_rect = original.get_rect(center=(200, 300))
    picture_rect = picture.get_rect(center=(model.x, model.y))

    def draw(_events):
        screen.fill((15, 60, 85))
        screen.blit(original, original_rect)
        screen.blit(picture, picture_rect)

    window.run(draw)


if __name__ == '__main__':
    main()
