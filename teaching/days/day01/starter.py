"""Day 1 edit exercise. Add a ship to the sea."""
import pygame

# Teacher supplied. Locate the shared course code when running this file directly.
if not __package__:
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from teaching.window import Window


def main():
    window = Window((800, 600), 'Battleship Lab | Day 1', fps=60)
    screen = window.screen
    sea = window.image('sea.png')
    sea = pygame.transform.scale(sea, (800, 600))
    ship = window.image('ship.png')
    ship = pygame.transform.scale(ship, (48, 144))

    # The top-left corner of the ship uses these pixel coordinates.
    x = 100
    y = 100
    background = (15, 60, 85)

    def draw(_events):
        screen.fill(background)
        screen.blit(sea, (0, 0))
        # EDIT — Add screen.blit(ship, (x, y)) here.

    window.run(draw)


if __name__ == '__main__':
    main()
