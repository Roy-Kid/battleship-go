"""Show how values change a sprite on the screen."""
import pygame

from teaching.window import Window


def show(work, args):
    starting_values, turn = work
    x, y, width, height = starting_values()
    angle = 0
    notice = 'Arrow keys: move  |  R: rotate  |  Space: reset'
    window = Window((640, 500), 'Day 1 · Data and operations')
    sea = pygame.transform.scale(window.image('sea.png'), window.screen.get_size())
    ship = window.image('ship.png')
    font = window.font(16)

    def frame(events):
        nonlocal x, y, angle, notice
        for event in events:
            if event.type != pygame.KEYDOWN:
                continue
            if event.key == pygame.K_SPACE:
                x, y, _, _ = starting_values()
                angle = 0
            elif event.key == pygame.K_r:
                try:
                    angle = turn(angle)
                except NotImplementedError as task:
                    notice = str(task)
            elif event.key in (pygame.K_LEFT, pygame.K_RIGHT):
                x += 10 if event.key == pygame.K_RIGHT else -10
            elif event.key in (pygame.K_UP, pygame.K_DOWN):
                y += 10 if event.key == pygame.K_DOWN else -10
        window.screen.blit(sea, (0, 0))
        image = pygame.transform.rotate(pygame.transform.scale(ship, (width, height)), angle)
        window.screen.blit(image, image.get_rect(center=(x, y)))
        window.screen.blit(font.render(notice, True, 'white'), (20, 20))
        window.screen.blit(font.render(f'x = {x}, y = {y}, angle = {angle}', True, 'white'), (20, 45))

    window.run(frame, smoke=args.smoke)
