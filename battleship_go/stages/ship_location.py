"""Drag, rotate and lock a fleet using the board's placement rules."""
import pygame

from battleship_go.board import Board
from battleship_go.gui.button import Button
from battleship_go.gui.label import Label
from battleship_go.ship import Battleship, Cruiser, Destroyer, RescueShip, Submarine


class ShipLocation:
    def __init__(self, maps, sprites):
        self.maps = maps
        self.sprites = sprites
        self.board = Board()
        for ship in (RescueShip(0, 12, True), Battleship(3, 5, True),
                     Cruiser(7, 5, True), Destroyer(11, 5, True), Submarine(14, 6, True)):
            self.board.place(ship)
        self.lock = Button('Lock ships', 190, 430, 110, 40)
        self.rotate = Button('Rotate', 325, 430, 90, 40)
        self.status = Label(85, 403, '')
        self.selected = None
        self.drag_offset = None

    def handle(self, event, session):
        if session.state['ready'] or session.pending:
            return
        if self.lock.clicked(event):
            session.ready(self.board.ships)
            return
        if self.maps.handle(event):
            self.drag_offset = None
            return
        if not self.maps.ally_map_selected:
            return
        if self.selected is not None and (
            self.rotate.clicked(event) or
            (event.type == pygame.KEYDOWN and event.key == pygame.K_r)
        ):
            ship = next(ship for ship in self.board.ships if ship.name == self.selected)
            ship.rotate()
            self.board.place(ship)
            return
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            cell = self.maps.grid.cell_at(event.pos)
            for ship in self.board.ships:
                if cell in ship.cells():
                    self.selected = ship.name
                    self.drag_offset = cell[0] - ship.x, cell[1] - ship.y
                    break
        elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            if self.drag_offset is None:
                return
            cell = self.maps.grid.cell_at(event.pos)
            if cell is not None:
                self.board.place(self.dragged_ship(cell))
            self.drag_offset = None

    def dragged_ship(self, cell):
        ship = next(ship for ship in self.board.ships if ship.name == self.selected)
        dx, dy = self.drag_offset
        ship.move_to(cell[0] - dx, cell[1] - dy)
        return ship

    def draw(self, screen, session):
        self.maps.draw(screen)
        ready = session.state['ready'] or session.pending
        if self.maps.ally_map_selected:
            self.maps.grid.draw_selected_tile(screen)
            cursor = self.maps.grid.cell_at(pygame.mouse.get_pos())
            for ship in self.board.ships:
                selected = ship.name == self.selected
                if selected and self.drag_offset is not None and cursor is not None:
                    ship = self.dragged_ship(cursor)
                self.sprites.draw(screen, ship, selected=selected and not ready)
        if ready or session.error:
            self.status.change_text(session.error or 'Waiting for confirmation…')
            self.status.draw(screen)
        if not ready:
            self.lock.draw(screen)
            if self.selected and self.maps.ally_map_selected:
                self.rotate.draw(screen)
