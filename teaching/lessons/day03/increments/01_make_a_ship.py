"""Create a Ship from the same values used in Day 2's dictionary."""
from teaching.lab import Lab
from teaching.ship import Scout


def main():
    # EDIT A — Change the two starting coordinates from 4, 1 to 2, 3.
    scout = Scout(4, 1)

    def draw(lab):
        lab.ship(scout, selected=True)
        lab.panel('One Ship object', f'Name: {scout.name}', f'Start: {(scout.x, scout.y)}',
                  f'Cells: {scout.cells()}')

    Lab('Make a Scout', 'Change the starting coordinates. Save and run again.').run(draw)


if __name__ == '__main__':
    main()
