"""Two instances of the same class take separate orders."""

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


def main():
    scout = Ship('Scout', 4, 1)
    cruiser = Ship('Cruiser', 6, 2, vertical=True)
    fleet = [scout, cruiser]
    # EDIT C — Change 0 to 1. The first R press should turn Cruiser.
    selected = 0

    def order(key):
        nonlocal selected
        if key in ('1', '2'):
            selected = int(key) - 1
        if key == 'r':
            fleet[selected].rotate()

    def draw(lab):
        for i, ship in enumerate(fleet):
            lab.ship(ship, selected=i == selected)
        lab.panel(f'Orders go to {fleet[selected].name}',
                  f'Scout: {scout.cells()}', f'Cruiser: {cruiser.cells()}')

    Lab('Command two ships', 'Press 1 or 2 to select a ship. R gives the turn order.').run(draw, key=order)


if __name__ == '__main__':
    main()
