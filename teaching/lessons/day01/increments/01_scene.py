"""Draw a sea scene and change where the ship starts."""
import pygame

from teaching.lessons.day01.solution import ShipSprite
from teaching.window import Window


def main():
    # Teacher supplied. The shared window handles events and refreshes the scene.
    window = Window((800, 600), '01 Scene | Change position and drawing order', fps=10)
    screen = window.screen

    # [Focus 1] Loading gets the asset. blit draws it.
    sea = window.image('sea.png')
    sea = pygame.transform.scale(sea, (800, 600))
    ship = window.image('ship.png')

    # [Focus 2] The coordinates give the ship's top-left corner.
    model = ShipSprite(x=200, y=180)
    background = (15, 60, 85)

    def draw(_events):
        model.move(1, 0)  # Move one pixel to the right on each frame.
        # [Focus 3] Swap the two blit lines and see which image covers the other.
        screen.fill(background)
        screen.blit(sea, (0, 0))
        screen.blit(ship, (model.x, model.y))

    window.run(draw)


if __name__ == '__main__':
    main()
