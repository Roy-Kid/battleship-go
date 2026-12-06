"""Two instances of the same class take separate orders."""
from teaching.lab import Lab
from teaching.ship import Scout, Cruiser


def main():
    scout = Scout(4, 1)
    cruiser = Cruiser(6, 2, vertical=True)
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
