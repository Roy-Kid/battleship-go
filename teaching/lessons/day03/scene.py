"""Display the attributes of two instances after rotating just one."""
from teaching.lab import Lab, LEFT, TOP


def show(work, args):
    ship_type, cruiser_type = work
    scout = ship_type('Scout', 2, 4, 1, 2)
    cruiser = cruiser_type(6, 2)
    scout.rotate()

    def draw(lab):
        for ship in (scout, cruiser):
            lab.grid.ship((LEFT, TOP), ship.x, ship.y, ship.length, ship.vertical,
                          width=ship.width)
        lab.panel(f'{scout.name}: {scout.vertical}', f'{cruiser.name}: {cruiser.vertical}')

    Lab('Classes and objects', 'Rotate one instance and compare their directions.').run(
        draw, smoke=args.smoke
    )
