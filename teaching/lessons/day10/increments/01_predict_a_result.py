"""Turn a prediction about the board into an assertion."""
from teaching.board import Board
from teaching.ship import Scout


def main():
    board = Board()
    board.place(Scout(4, 1))
    first = board.receive_shot(4, 1)
    # EDIT A — First try 'sunk' instead of 'hit' and read the error.
    expected = 'hit'
    actual = first['kind']
    print(f'Expected {expected}; board reported {actual}.')
    assert actual == expected
    print('PASS: first shot')


if __name__ == '__main__':
    main()
