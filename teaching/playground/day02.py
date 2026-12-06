"""第 2 课 · 用元组、字典和列表描述舰队。"""
from teaching.board import Board
from teaching.ship import Cruiser, Scout
from teaching.lessons.day02.solution import StartingBoard
from teaching.lesson import run
from teaching.lessons.day02.scene import show


class PracticeBoard(Board):
    def __init__(self):
        super().__init__()
        # TODO A: 修改起始格子。
        position = (2, 3)
        # TODO B: 创建纵向的巡洋舰。
        self.place(Cruiser(*position, vertical=False))
        # TODO C: 创建侦察舰并调用 self.place 部署它。


if __name__ == '__main__':
    run(show, PracticeBoard, StartingBoard)
