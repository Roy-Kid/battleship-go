"""Give one object an order through a method."""
from teaching.lab import Lab
from teaching.ship import Scout


def main():
    scout = Scout(4, 1)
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
