"""Let the board remember a target and reject a repeat."""
from teaching.lab import Lab
from teaching.board import Board
from teaching.ship import Scout


def main():
    board = Board()
    board.place(Scout(4, 1))
    message = 'Click the same cell twice.'
    # EDIT B — Change the first recorded target to (0, 1).
    board.receive_shot(0, 0)

    def shoot(x, y):
        nonlocal message
        try:
            result = board.receive_shot(x, y)
            message = f"{(x, y)}: {result['kind']}"
        except ValueError as error:
            message = str(error)

    def draw(lab):
        for ship in board.ships:
            lab.ship(ship)
        lab.shots(board.shot_report())
        lab.panel(message, f"Recorded shots: {len(board.targeted_cells)}",
                  'A repeat leaves the recorded count alone.')

    Lab('Already tried?', 'Click the pre-marked cell. Then click a fresh water cell.').run(draw, click=shoot)


if __name__ == '__main__':
    main()
