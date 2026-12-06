"""Reproduce duplicate-shot counting with the same inputs each run."""
from teaching.board import Board


class ShotCounter:
    def __init__(self):
        self.board = Board()
        self.count = 0

    def fire(self, x, y):
        result = self.board.receive_shot(x, y)
        self.count += 1
        return result


def show(work, args):
    counter_type, check_count = work
    counter = counter_type()
    counter.fire(4, 5)
    try:
        counter.fire(4, 5)
    except ValueError:
        print('The board rejected the repeated shot.')
    print(f'Count after one valid shot and one repeat: {counter.count}')
    check_count(counter.count)
    print('PASS')
