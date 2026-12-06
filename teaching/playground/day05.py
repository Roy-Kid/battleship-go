"""第 5 课 · 向棋盘查询一次射击的结果。"""
from teaching.board import Board
from teaching.lessons.day05.scene import show
from teaching.lesson import run


class PracticeBoard(Board):
    def shot_result(self, target):
        # TODO A: 检查目标是否被船覆盖，空水面返回 miss。
        # Return {'kind': 'miss', 'ship': None} for water.
        # TODO B: 判断是否击沉时，把当前命中的格子也算进去。
        raise NotImplementedError('TODO A: 检查目标是否被船覆盖，空水面返回 miss。')


if __name__ == '__main__':
    run(show, PracticeBoard, Board)
