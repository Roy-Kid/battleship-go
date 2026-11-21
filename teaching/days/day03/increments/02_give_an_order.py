"""Give one object an order through a method."""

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
    # EDIT B — Remove the # from the next line and run again.
    # scout.rotate()

    def order(key):
        if key == 'r':
            scout.rotate()

    def draw(lab):
        lab.ship(scout, selected=True)
        lab.panel('Which cell stays put?', f'Vertical: {scout.vertical}', f'Cells: {scout.cells()}')

    Lab('Give Scout an order', 'Press R to run the same method again.').run(
        draw, key=order)


if __name__ == '__main__':
    main()
