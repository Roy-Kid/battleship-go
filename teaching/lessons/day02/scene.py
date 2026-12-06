from teaching.lab import Lab


def show(board_type, args):
    board = board_type()

    def draw(lab):
        for ship in board.ships:
            lab.ship(ship)
        lab.panel(f'Ships: {len(board.ships)}',
                  *(f'{s.name}: {s.cells()}' for s in board.ships))

    Lab('Fleet', 'Edit the fleet, save, and run again.').run(draw, smoke=args.smoke)
