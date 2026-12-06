"""Teacher-supplied layout for single-board experiments."""
import pygame

from teaching.board_view import BoardView, GOLD, INK, MINT
from teaching.window import Window

LEFT, TOP, CELL = 60, 110, 40


class Lab:
    def __init__(self, title, controls, *, fps=30):
        self.window = Window((1000, 650), f'Battleship Lab | {title}', fps=fps)
        self.screen = self.window.screen
        self.grid = BoardView(self.window, CELL)
        self.font = self.window.font(17)
        self.title = self.window.font(25)
        self.heading = title
        self.controls = controls

    def run(self, draw, *, click=None, key=None, smoke=False):
        def frame(events):
            for event in events:
                if event.type == pygame.KEYDOWN and key:
                    key(pygame.key.name(event.key))
                elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and click:
                    cell = self.grid.cell_at(event.pos, (LEFT, TOP))
                    if cell is not None:
                        click(*cell)
            self.screen.fill((9, 28, 42))
            self.text(self.heading, LEFT, 30, GOLD, self.title)
            self.text(self.controls, LEFT, 598)
            self.grid.draw((LEFT, TOP))
            draw(self)

        self.window.run(frame, smoke=smoke)

    def text(self, line, x, y, color=INK, font=None):
        self.screen.blit((font or self.font).render(str(line), True, color), (x, y))

    def panel(self, *lines):
        for i, line in enumerate(lines):
            self.text(line, 510, 116 + i * 34, GOLD if i == 0 else INK)

    def outline(self, x, y, color=GOLD):
        self.grid.outline((LEFT, TOP), (x, y), color)

    def ship(self, ship, *, selected=False):
        self.grid.ship((LEFT, TOP), ship.x, ship.y, ship.length, ship.vertical, width=ship.width)
        for x, y in ship.cells():
            self.outline(x, y, GOLD if selected else MINT)

    def shots(self, report):
        self.grid.shots((LEFT, TOP), report)
