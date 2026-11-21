"""Two ships share one board's placement rules."""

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
        if not self.can_place(ship):
            return False
        self._ships[ship.name] = ship.copy()
        return True


def main():
    board = Board()
    board.place(Ship('Scout', 4, 1))
    board.place(Ship('Cruiser', 6, 2, vertical=True))
    # EDIT C — Change this to 'Cruiser' to give it the first move.
    chosen = 'Scout'
    message = 'Predict, then click.'

    def select(key):
        nonlocal chosen
        if key in ('1', '2'):
            chosen = 'Scout' if key == '1' else 'Cruiser'

    def try_place(x, y):
        nonlocal message
        candidate = Ship(chosen, x, y, vertical=chosen == 'Cruiser')
        if board.place(candidate):
            message = f'{chosen} moved to {(x, y)}.'
        else:
            message = f'Cannot place {chosen} there.'

    def draw(lab):
        for ship in board.ships:
            lab.ship(ship, selected=ship.name == chosen)
        lab.panel('Sharing the harbor', f'Selected: {chosen}', message,
                  'Try Scout at (5, 2) and then at (4, 5).')

    Lab('Share the harbor', 'Press 1 or 2 to choose. Click to try a new starting cell.').run(
        draw, click=try_place, key=select)


if __name__ == '__main__':
    main()
