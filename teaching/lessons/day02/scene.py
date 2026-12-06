"""Draw the data records before introducing our first model class."""
from teaching.lab import Lab, LEFT, TOP


def show(make_fleet, args):
    fleet = make_fleet()

    def draw(lab):
        for record in fleet:
            lab.grid.ship((LEFT, TOP), *record['position'], record['length'], record['vertical'])
        lab.panel(f'Ships: {len(fleet)}', *(str(record) for record in fleet))

    Lab('Data structures', 'Edit the fleet, save, and run again.').run(draw, smoke=args.smoke)
