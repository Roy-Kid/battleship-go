"""Compare two separate coordinate values with a tuple."""


from teaching.lab import Lab


def main():
    col, row = 2, 3

    def click(x, y):
        nonlocal col, row
        col, row = x, y

    def draw(lab):
        lab.outline(col, row, (255, 255, 255))
        lab.panel('Separate values', f'col = {col}', f'row = {row}',
                  f'The highlighted cell is ({col}, {row}).')

    Lab('00 Separate column and row', 'Click a cell and watch both numbers.', fps=60).run(draw, click=click)


if __name__ == '__main__':
    main()
