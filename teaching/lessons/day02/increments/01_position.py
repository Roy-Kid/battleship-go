"""Select a board cell with a tuple."""
from teaching.lab import Lab
from teaching.ship import Scout


def main():
    # EDIT A1/A2 — Change the starting cell, then save and restart.
    position = (2, 3)
    scout = Scout(*position)

    def draw(lab):
        position = (scout.x, scout.y)
        lab.outline(position[0], position[1], (255, 255, 255))
        lab.panel('Position tuple', f'position = {position}',
                  'First entry selects the column.', 'Second entry selects the row.')

    Lab('01 Tuple selects a board cell', 'Click a cell to replace the tuple.', fps=60).run(draw, click=scout.move_to)


if __name__ == '__main__':
    main()
