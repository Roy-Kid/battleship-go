"""Render and control one ship in the Pygame window."""
import pygame

from teaching.window import Window


class ShipScene:
    def __init__(self, ship_type):
        self.ship_type = ship_type
        self.ship = ship_type()
        self.window = Window((640, 500), 'Day 1 · Ship controls')
        self.sea = pygame.transform.scale(self.window.image('sea.png'), self.window.screen.get_size())
        self.sprite = self.window.image('ship.png')
        self.font = self.window.font(16)
        self.notice = 'Arrow keys: move  |  R: rotate  |  Space: reset'

    def key_down(self, key):
        if key == pygame.K_SPACE:
            self.ship = self.ship_type()
        elif key == pygame.K_r:
            try:
                self.ship.rotate()
            except NotImplementedError as task:
                self.notice = str(task)
        elif key in (pygame.K_LEFT, pygame.K_RIGHT):
            self.ship.move(10 if key == pygame.K_RIGHT else -10, 0)
        elif key in (pygame.K_UP, pygame.K_DOWN):
            self.ship.move(0, 10 if key == pygame.K_DOWN else -10)

    def frame(self, events):
        for event in events:
            if event.type == pygame.KEYDOWN:
                self.key_down(event.key)
        ship = self.ship
        screen = self.window.screen
        screen.blit(self.sea, (0, 0))
        scaled = pygame.transform.scale(self.sprite, (ship.width, ship.height))
        rotated = pygame.transform.rotate(scaled, ship.angle)
        screen.blit(rotated, rotated.get_rect(center=(ship.x, ship.y)))
        screen.blit(self.font.render(self.notice, True, 'white'), (20, 20))
        state = f'x = {ship.x}, y = {ship.y}, angle = {ship.angle}'
        screen.blit(self.font.render(state, True, 'white'), (20, 45))


def show(ship_type, args):
    scene = ShipScene(ship_type)
    scene.window.run(scene.frame, smoke=args.smoke)
