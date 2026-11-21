"""A small display bug for students to reproduce and fix."""

# Teacher supplied. Locate the shared course code when running this file directly.
if not __package__:
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[4]))

import random

# READ — The game definitions used by this checkpoint are included here.
LENGTHS = {'Carrier': 4, 'Cruiser': 3, 'Scout': 2}


class Ship:
    def __init__(self, name, x, y, vertical=False):
        self.name = name
        self.x = x
        self.y = y
        self.vertical = vertical

    @property
    def length(self):
        return LENGTHS[self.name]

    def move_to(self, x, y):
        self.x, self.y = x, y

    def rotate(self):
        self.vertical = not self.vertical

    def cells(self):
        if self.vertical:
            return [(self.x, self.y + step) for step in range(self.length)]
        return [(self.x + step, self.y) for step in range(self.length)]

    def copy(self):
        return Ship(self.name, self.x, self.y, self.vertical)

    def to_record(self):
        return {'name': self.name, 'x': self.x, 'y': self.y, 'vertical': self.vertical}

    @classmethod
    def from_record(cls, record):
        if not isinstance(record, dict) or not isinstance(record.get('name'), str):
            raise ValueError('Unknown ship.')
        name = record['name']
        if name not in LENGTHS:
            raise ValueError('Unknown ship.')
        x, y, vertical = record.get('x'), record.get('y'), record.get('vertical')
        if type(x) is not int or type(y) is not int or type(vertical) is not bool:
            raise ValueError('Invalid ship coordinates.')
        return cls(name, x, y, vertical)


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




def scout_board():
    board = Board()
    board.place(Ship('Scout', 4, 1))
    return board



class ShotCounter:
    def __init__(self, board):
        self.board = board
        self.count = 0

    def shoot(self, x, y):
        # EDIT B — Move this line below receive_shot() so a repeat skips it.
        self.count += 1
        self.board.receive_shot(x, y)


def main():
    counter = ShotCounter(scout_board())
    counter.shoot(4, 1)
    try:
        counter.shoot(4, 1)
    except ValueError:
        print('Board rejected the repeat.')
    expected = 1
    print(f'Expected counter: {expected}. Actual counter: {counter.count}.')
    assert counter.count == expected, 'The display counted a rejected shot.'
    print('PASS: the repeat leaves the count alone.')


if __name__ == '__main__':
    main()
