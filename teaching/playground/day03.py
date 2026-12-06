"""第 3 课 · 分别向两艘船下达命令。"""
from teaching.lessons.day03.scene import show
from teaching.lesson import run
from teaching import ship as solution


class Ship:
    def __init__(self, name, x, y, width, length, vertical=False):
        # TODO A: 在 self 上保存名称、坐标、宽度、长度和朝向。
        raise NotImplementedError('TODO A: 在 self 上保存名称、坐标、宽度、长度和朝向。')

    def rotate(self):
        # TODO B: 在 rotate 中切换 self.vertical。
        raise NotImplementedError('TODO B: 在 rotate 中切换 self.vertical。')


class Cruiser(Ship):
    def __init__(self, x, y, vertical=False):
        # TODO C: 用 super() 初始化宽一格、长三格的 Cruiser。
        raise NotImplementedError('TODO C: 用 super() 初始化宽一格、长三格的 Cruiser。')


if __name__ == '__main__':
    run(show, (Ship, Cruiser), (solution.Ship, solution.Cruiser))
