"""第 4 课 · 把舰队放进棋盘。"""
from teaching.board import Board
from teaching.lessons.day04.scene import show
from teaching.lesson import run


class PracticeBoard(Board):
    def can_place(self, ship):
        # TODO A: 在 can_place 中收集其他船占用的格子。
        # TODO B: 逐格检查边界和重叠。
        raise NotImplementedError('TODO A: 在 can_place 中收集其他船占用的格子。')


if __name__ == '__main__':
    run(show, PracticeBoard, Board)
