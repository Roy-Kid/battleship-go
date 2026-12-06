"""A small display bug for students to reproduce and fix."""
from teaching.board import Board


class ShotCounter:
    def __init__(self, board):
        self.board = board
        self.count = 0

    def shoot(self, x, y):
        # EDIT B — Move this line below receive_shot() so a repeat skips it.
        self.count += 1
        self.board.receive_shot(x, y)


def main():
    counter = ShotCounter(Board())
    counter.shoot(4, 1)
    try:
        counter.shoot(4, 1)
    except ValueError:
        print('Board rejected the repeat.')
    expected = 1
    print(f'Expected counter: {expected}. Actual counter: {counter.count}.')
    assert counter.count == expected, 'The display counted a rejected shot.'
    print('PASS: the repeat leaves the count alone.')


if __name__ == '__main__':
    main()
