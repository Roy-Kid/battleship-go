"""第 1 课 · 移动、缩放并旋转一艘船。"""

from teaching.lessons.day01 import solution
from teaching.lessons.day01.scene import show
from teaching.lesson import run


def starting_values():
    x, y = 200, 180
    # TODO A: 修改起始位置 x 和 y。
    width, height = 60, 120
    # TODO B: 修改 width 和 height。
    return x, y, width, height


def turn(angle):
    # TODO C: 在 turn 中返回原角度加 90，然后按两次 R。
    raise NotImplementedError('TODO C: 在 turn 中返回原角度加 90，然后按两次 R。')


if __name__ == '__main__':
    run(show, (starting_values, turn), (solution.starting_values, solution.turn))
