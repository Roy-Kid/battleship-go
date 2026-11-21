"""Draw a sea scene and change where the ship starts."""
import pygame


# Teacher supplied. Locate the shared course code when running this file directly.
if not __package__:
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[4]))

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
    x = 200
    y = 180
    background = (15, 60, 85)

    def draw(_events):
        nonlocal x
        x = x + 1  # Move one pixel to the right on each frame.
        # [Focus 3] Swap the two blit lines and see which image covers the other.
        screen.fill(background)
        screen.blit(sea, (0, 0))
        screen.blit(ship, (x, y))

    window.run(draw)


if __name__ == '__main__':
    main()
