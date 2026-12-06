"""Try moving a Scout near a Cruiser or off the edge."""
from teaching.lab import Lab
from teaching.ship import Cruiser, Scout


def show(board_type, args):
    board = board_type()
    board.place(Cruiser(6, 2, True))
    board.place(Scout(4, 1))
    edge = board.place(Scout(9, 1))
    overlap = board.place(Scout(5, 2))
    free = board.place(Scout(2, 3))
    print(f'Edge: {edge} · Overlap: {overlap} · Free space: {free}')

    def draw(lab):
        for ship in board.ships:
            lab.ship(ship)
        lab.panel(f'Edge: {edge}', f'Overlap: {overlap}', f'Free space: {free}')

    Lab('Object composition', 'Predict which moves the board accepts.').run(
        draw, smoke=args.smoke
    )
