"""Place ships and record shots on a 20 by 20 board."""
from copy import copy

from battleship_go.ship import FLEET

SIZE = 20


class Board:
    def __init__(self):
        self._ships = {}
        self._shots = {}

    @property
    def ships(self):
        return tuple(copy(ship) for ship in self._ships.values())

    @staticmethod
    def inside(x, y):
        return type(x) is int and type(y) is int and 0 <= x < SIZE and 0 <= y < SIZE

    def place(self, ship):
        ship_type = FLEET.get(ship.name)
        if self._shots or ship_type is None:
            return False
        expected = ship_type(0, 0)
        if (ship.width, ship.length) != (expected.width, expected.length):
            return False
        proposed = ship.cells()
        occupied = {cell for name, placed in self._ships.items()
                    if name != ship.name for cell in placed.cells()}
        if not all(self.inside(*cell) for cell in proposed) or proposed & occupied:
            return False
        self._ships[ship.name] = copy(ship)
        return True

    @property
    def complete(self):
        return self._ships.keys() == FLEET.keys()

    @property
    def defeated(self):
        return self.complete and all(ship.cells() <= self._shots.keys()
                                     for ship in self._ships.values())

    def receive_shot(self, x, y):
        if not self.inside(x, y):
            raise ValueError('Aim inside the board.')
        cell = (x, y)
        if cell in self._shots:
            raise ValueError('You already fired there.')
        result = {'x': x, 'y': y, 'kind': 'miss', 'ship': None}
        for ship in self._ships.values():
            occupied = ship.cells()
            if cell in occupied:
                sunk = (occupied - {cell}) <= self._shots.keys()
                result.update(kind='sunk' if sunk else 'hit', ship=ship.name)
                break
        self._shots[cell] = result
        return result.copy()

    def shot_report(self):
        return [result.copy() for result in self._shots.values()]
