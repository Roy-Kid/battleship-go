"""Render the original ship art on the cells supplied by the model."""
import pygame

from battleship_go.window import Window


class ShipSprites:
    def __init__(self, grid):
        self.grid = grid
        self.images = {
            name: Window.image(path) for name, path in {
                'Battleship': 'ships/battleship/batleship.png',
                'Cruiser': 'ships/cruiser/cruiser.png',
                'Destroyer': 'ships/destroyer/destroyer.png',
                'Rescue Ship': 'ships/rescue_ship/rescue_ship.png',
                'Submarine': 'ships/submarine/submarine.png',
            }.items()
        }

    def draw(self, screen, ship, *, selected=False):
        tile = self.grid.tile_size
        columns, rows = ship.size
        image = self.images[ship.name]
        if not ship.vertical:
            image = pygame.transform.rotate(image, 90)
        image = pygame.transform.scale(image, (columns * tile, rows * tile))
        area = screen.blit(image, self.grid.position((ship.x, ship.y)))
        if selected:
            pygame.draw.rect(screen, '#AEC301', area, 1)
