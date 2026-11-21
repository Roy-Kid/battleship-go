"""A board manages placement, occupied cells and incoming shots."""
import random

from teaching.refactored.ship import LENGTHS, Ship

SIZE = 10


def cells_fit(proposed, occupied):
    return all(0 <= x < SIZE and 0 <= y < SIZE and (x, y) not in occupied
               for x, y in proposed)


class Board:
    def __init__(self):
        self._ships = {}
        self._shots = {}

    @property
    def ships(self):
        return tuple(ship.copy() for ship in self._ships.values())

    @property
    def complete(self):
        return len(self._ships) == len(LENGTHS)

    def inside(self, x, y):
        return 0 <= x < SIZE and 0 <= y < SIZE

    def can_place(self, ship):
        occupied = {cell for other in self._ships.values()
                    if other.name != ship.name for cell in other.cells()}
        return cells_fit(ship.cells(), occupied)

    def place(self, ship):
        if self._shots or not self.can_place(ship):
            return False
        self._ships[ship.name] = ship.copy()
        return True

    def fleet_records(self):
        return [ship.to_record() for ship in self._ships.values()]

    @classmethod
    def from_fleet(cls, records):
        if not isinstance(records, list) or len(records) != len(LENGTHS):
            raise ValueError('Place all three ships first.')
        board = cls()
        for record in records:
            ship = Ship.from_record(record)
            if ship.name in board._ships:
                raise ValueError('Duplicate ship.')
            if not board.place(ship):
                raise ValueError('Ships overlap or leave the board.')
        return board

    @classmethod
    def random_fleet(cls, rng=None):
        rng = random if rng is None else rng
        board = cls()
        for name in LENGTHS:
            candidates = [Ship(name, x, y, vertical)
                          for x in range(SIZE) for y in range(SIZE)
                          for vertical in (False, True)]
            choices = [ship for ship in candidates if board.can_place(ship)]
            board.place(rng.choice(choices))
        return board

    @property
    def targeted_cells(self):
        return set(self._shots)

    def receive_shot(self, x, y):
        if type(x) is not int or type(y) is not int or not self.inside(x, y):
            raise ValueError('Aim inside the board.')
        target = (x, y)
        # Reject a repeat before changing the board.
        if target in self._shots:
            raise ValueError('Already fired here. Choose another cell.')
        result = {'kind': 'miss', 'ship': None}
        for ship in self._ships.values():
            covered = ship.cells()
            if target in covered:
                result = {'kind': 'hit', 'ship': ship.name}
                if all(cell == target or cell in self._shots for cell in covered):
                    result['kind'] = 'sunk'
                break
        self._shots[target] = result
        return result.copy()

    def shot_report(self):
        return {f'{x},{y}': shot.copy() for (x, y), shot in self._shots.items()}

    def statistics(self):
        shots = len(self._shots)
        hits = sum(shot['kind'] != 'miss' for shot in self._shots.values())
        sunk = sum(shot['kind'] == 'sunk' for shot in self._shots.values())
        return {'shots': shots, 'hits': hits, 'sunk': sunk,
                'accuracy': round(100 * hits / shots) if shots else 0,
                'score': hits * 10 + sunk * 50}
