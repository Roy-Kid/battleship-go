"""Observe three shot outcomes and a rejected repeat."""
from teaching.lab import Lab
from teaching.ship import Scout


def show(board_type, args):
    board = board_type()
    board.place(Scout(4, 4))
    results = [board.receive_shot(*cell)['kind'] for cell in ((1, 1), (4, 4), (5, 4))]
    try:
        board.receive_shot(4, 4)
    except ValueError as repeat:
        results.append(str(repeat))
    print(*results, sep=' | ')

    def draw(lab):
        lab.ship(board.ships[0])
        lab.shots(board.shot_report())
        lab.panel(*results)

    Lab('Encapsulation', 'The board owns the record of incoming shots.').run(
        draw, smoke=args.smoke
    )
