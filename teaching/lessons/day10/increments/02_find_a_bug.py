"""重现重复射击导致的计数错误。"""
from teaching.board import Board


class ShotCounter:
    def __init__(self, board):
        self.board = board
        self.count = 0

    def shoot(self, x, y):
        # 练习 B — 把计数更新移到 receive_shot 成功返回之后。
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
