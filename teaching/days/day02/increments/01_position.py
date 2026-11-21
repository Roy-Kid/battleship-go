"""Select a board cell with a tuple."""

# Teacher supplied. Locate the shared course code when running this file directly.
if not __package__:
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[4]))

from teaching.lab import Lab


def main():
    # EDIT A1/A2 — PPT 4. Change the starting cell, then save and restart.
    position = (2, 3)

    def click(x, y):
        nonlocal position
        # READ A — PPT 4. A click replaces the whole tuple.
        position = (x, y)

    def draw(lab):
        lab.outline(position[0], position[1], (255, 255, 255))
        lab.panel('Position tuple', f'position = {position}',
                  'First entry selects the column.', 'Second entry selects the row.')

    Lab('01 Tuple selects a board cell', 'Click a cell to replace the tuple.', fps=60).run(draw, click=click)


if __name__ == '__main__':
    main()
