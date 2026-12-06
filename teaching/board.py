"""A board manages placement, occupied cells and incoming shots."""
from copy import copy
import random

from teaching.ship import FLEET

SIZE = 10


class Board:
    def __init__(self):
        self._ships = {}
        self._shots = {}

    @property
    def ships(self):
        return tuple(copy(ship) for ship in self._ships.values())

    @property
    def complete(self):
        return self._ships.keys() == FLEET.keys()

    def inside(self, x, y):
        return type(x) is int and type(y) is int and 0 <= x < SIZE and 0 <= y < SIZE

    def can_place(self, ship):
        occupied = {cell for other in self.ships
                    if other.name != ship.name for cell in other.cells()}
        return all(self.inside(x, y) and (x, y) not in occupied for x, y in ship.cells())

    def place(self, ship):
        ship_type = FLEET.get(ship.name)
        if self._shots or ship_type is None or not self.can_place(ship):
            return False
        expected = ship_type(0, 0)
        if (ship.width, ship.length) != (expected.width, expected.length):
            return False
        self._ships[ship.name] = copy(ship)
        return True

    @property
    def defeated(self):
        return bool(self._ships) and all(
            cell in self._shots for ship in self._ships.values() for cell in ship.cells()
        )

    @classmethod
    def random_fleet(cls, rng=None):
        rng = random if rng is None else rng
        board = cls()
        for ship_type in FLEET.values():
            candidates = [ship_type(x, y, vertical)
                          for x in range(SIZE) for y in range(SIZE)
                          for vertical in (False, True)]
            choices = [ship for ship in candidates if board.can_place(ship)]
            board.place(rng.choice(choices))
        return board

    @property
    def targeted_cells(self):
        return set(self._shots)

    def receive_shot(self, x, y):
        if not self.inside(x, y):
            raise ValueError('Aim inside the board.')
        target = (x, y)
        # Reject a repeat before changing the board.
        if target in self._shots:
            raise ValueError('Already fired here. Choose another cell.')
        result = self.shot_result(target)
        self._shots[target] = result
        return result.copy()

    def shot_result(self, target):
        tried = self.targeted_cells
        for ship in self.ships:
            covered = ship.cells()
            if target in covered:
                sunk = all(cell == target or cell in tried for cell in covered)
                return {'kind': 'sunk' if sunk else 'hit', 'ship': ship.name}
        return {'kind': 'miss', 'ship': None}

    def shot_report(self):
        return [[x, y, shot.copy()] for (x, y), shot in self._shots.items()]

    def statistics(self):
        shots = len(self._shots)
        hits = sum(shot['kind'] != 'miss' for shot in self._shots.values())
        sunk = sum(shot['kind'] == 'sunk' for shot in self._shots.values())
        return {'shots': shots, 'hits': hits, 'sunk': sunk,
                'accuracy': round(100 * hits / shots) if shots else 0,
                'score': hits * 10 + sunk * 50}
