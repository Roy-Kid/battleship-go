"""Create a Ship from the same values used in Day 2's dictionary."""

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


def main():
    # EDIT A — Change the two starting coordinates from 4, 1 to 2, 3.
    scout = Ship('Scout', 4, 1)

    def draw(lab):
        lab.ship(scout, selected=True)
        lab.panel('One Ship object', f'Name: {scout.name}', f'Start: {(scout.x, scout.y)}',
                  f'Cells: {scout.cells()}')

    Lab('Make a Scout', 'Change the starting coordinates. Save and run again.').run(draw)


if __name__ == '__main__':
    main()
