"""The last new hit on a ship produces a sunk result."""
from teaching.lab import Lab
from teaching.board import Board
from teaching.ship import Scout


def main():
    board = Board()
    # EDIT C — Change False to True and predict Scout's two new target cells.
    board.place(Scout(4, 1, vertical=False))
    message = 'Can you sink Scout in exactly two shots?'

    def shoot(x, y):
        nonlocal message
        try:
            result = board.receive_shot(x, y)
            message = f"{(x, y)}: {result['kind'].upper()}"
        except ValueError as error:
            message = str(error)

    def draw(lab):
        for ship in board.ships:
            lab.ship(ship)
        lab.shots(board.shot_report())
        stats = board.statistics()
        lab.panel(message, f"Hits: {stats['hits']}   Sunk: {stats['sunk']}", f"Score: {stats['score']}")

    Lab('Sink the Scout', 'Click both ship cells and compare their markers.').run(draw, click=shoot)


if __name__ == '__main__':
    main()
