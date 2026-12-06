"""Two ships share one board's placement rules."""
from teaching.lab import Lab
from teaching.board import Board
from teaching.ship import Scout, Cruiser, FLEET


def main():
    board = Board()
    board.place(Scout(4, 1))
    board.place(Cruiser(6, 2, vertical=True))
    # EDIT C — Change this to 'Cruiser' to give it the first move.
    chosen = 'Scout'
    message = 'Predict, then click.'

    def select(key):
        nonlocal chosen
        if key in ('1', '2'):
            chosen = 'Scout' if key == '1' else 'Cruiser'

    def try_place(x, y):
        nonlocal message
        candidate = FLEET[chosen](x, y, vertical=chosen == 'Cruiser')
        if board.place(candidate):
            message = f'{chosen} moved to {(x, y)}.'
        else:
            message = f'Cannot place {chosen} there.'

    def draw(lab):
        for ship in board.ships:
            lab.ship(ship, selected=ship.name == chosen)
        lab.panel('Sharing the harbor', f'Selected: {chosen}', message,
                  'Try Scout at (5, 2) and then at (4, 5).')

    Lab('Share the harbor', 'Press 1 or 2 to choose. Click to try a new starting cell.').run(
        draw, click=try_place, key=select)


if __name__ == '__main__':
    main()
