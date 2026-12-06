"""Translate pixels to cells and draw the original map."""
import pygame

from battleship_go.board import SIZE
from battleship_go.window import Window


class Grid:
    tile_size = 16

    def __init__(self, pos_x, pos_y):
        self.origin = (pos_x, pos_y)
        span = SIZE * self.tile_size
        self.image = pygame.transform.scale(Window.image('map/tiled_sea.png'), (span, span))
        self.rect = self.image.get_rect(topleft=self.origin)

    def cell_at(self, position):
        if self.rect.collidepoint(position):
            left, top = self.origin
            x, y = position
            return (x - left) // self.tile_size, (y - top) // self.tile_size
        return None

    def position(self, cell):
        x, y = cell
        left, top = self.origin
        return left + x * self.tile_size, top + y * self.tile_size

    def draw(self, screen):
        screen.blit(self.image, self.origin)

    def draw_selected_tile(self, screen):
        cell = self.cell_at(pygame.mouse.get_pos())
        if cell is not None:
            pygame.draw.rect(screen, 'red',
                             (*self.position(cell), self.tile_size, self.tile_size), 2)
