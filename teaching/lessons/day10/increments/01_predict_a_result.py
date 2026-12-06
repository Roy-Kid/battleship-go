"""把对射击结果的预测写成断言。"""
from teaching.board import Board
from teaching.ship import Scout


def main():
    board = Board()
    board.place(Scout(4, 1))
    first = board.receive_shot(4, 1)
    # 练习 A — 先把预期的 hit 改为 sunk，阅读断言错误。
    expected = 'hit'
    actual = first['kind']
    print(f'Expected {expected}; board reported {actual}.')
    assert actual == expected
    print('PASS: first shot')


if __name__ == '__main__':
    main()
