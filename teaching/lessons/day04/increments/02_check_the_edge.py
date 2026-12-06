"""Let the board decide whether a candidate fits."""
from teaching.lab import Lab
from teaching.board import Board
from teaching.ship import Scout


def main():
    board = Board()
    board.place(Scout(4, 1))
    # EDIT B — Change this test from (9, 1) to (8, 1).
    target = (9, 1)
    message = ''

    def try_place(x, y):
        nonlocal target, message
        target = (x, y)
        candidate = Scout(x, y)
        if board.place(candidate):
            message = 'Accepted. Both cells fit.'
        else:
            message = 'Rejected. Scout keeps its old position.'

    def draw(lab):
        for ship in board.ships:
            lab.ship(ship)
        lab.outline(*target)
        lab.panel('Scout needs TWO cells', f'Tried {target}', message,
                  f'Scout: {board.ships[0].cells()}')

    try_place(*target)
    Lab('Will Scout fit?', 'Click the last two columns and compare the outcomes.').run(draw, click=try_place)


if __name__ == '__main__':
    main()
