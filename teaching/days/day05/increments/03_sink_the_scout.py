"""The last new hit on a ship produces a sunk result."""

# Teacher supplied. Locate the shared course code when running this file directly.
if not __package__:
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[4]))

from teaching.lab import Lab

# READ — The game definitions used by this checkpoint are included here.
class Ship:
    def __init__(self, name, x, y, vertical=False):
        self.name = name
        self.x = x
        self.y = y
        self.vertical = vertical
        lengths = {'Carrier': 4, 'Cruiser': 3, 'Scout': 2}
        self.length = lengths[name]

    def cells(self):
        if self.vertical:
            return [(self.x, self.y + step) for step in range(self.length)]
        return [(self.x + step, self.y) for step in range(self.length)]

    def rotate(self):
        self.vertical = not self.vertical

    def copy(self):
        return Ship(self.name, self.x, self.y, self.vertical)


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


def main():
    board = Board()
    # EDIT C — Change False to True and predict Scout's two new target cells.
    board.place(Ship('Scout', 4, 1, vertical=False))
    message = 'Can you sink Scout in exactly two shots?'

    def shoot(x, y):
        nonlocal message
        try:
            result = board.receive_shot(x, y)
            message = f"{(x, y)}: {result['kind'].upper()}"
        except ValueError as error:
            message = str(error)

    def draw(lab):
        for ship in board.ships:
            lab.ship(ship)
        lab.shots(board.shot_report())
        stats = board.statistics()
        lab.panel(message, f"Hits: {stats['hits']}   Sunk: {stats['sunk']}", f"Score: {stats['score']}")

    Lab('Sink the Scout', 'Click both ship cells and compare their markers.').run(draw, click=shoot)


if __name__ == '__main__':
    main()
