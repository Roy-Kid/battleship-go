"""Ask a Board object to handle one shot."""
from teaching.lab import Lab
from teaching.board import Board
from teaching.ship import Scout


def main():
    board = Board()
    board.place(Scout(4, 1))
    # EDIT A — Try (4, 1) in place of (0, 0).
    target = (0, 0)
    result = board.receive_shot(*target)

    def draw(lab):
        for ship in board.ships:
            lab.ship(ship)
        lab.shots(board.shot_report())
        lab.panel(f'Shot at {target}', f"Result: {result['kind']}",
                  'Which cell would give a different result?')

    Lab('Hit or miss?', 'Change the target in Python. Save and run again.').run(draw)


if __name__ == '__main__':
    main()
