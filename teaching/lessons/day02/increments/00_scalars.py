"""Compare two separate coordinate values with a tuple."""
from teaching.lab import Lab
from teaching.ship import Scout


def main():
    scout = Scout(2, 3)

    def draw(lab):
        col, row = scout.x, scout.y
        lab.outline(col, row, (255, 255, 255))
        lab.panel('Separate values', f'col = {col}', f'row = {row}',
                  f'The highlighted cell is ({col}, {row}).')

    Lab('00 Separate column and row', 'Click a cell and watch both numbers.', fps=60).run(draw, click=scout.move_to)


if __name__ == '__main__':
    main()
