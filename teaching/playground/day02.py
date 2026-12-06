"""第 2 课 · 用元组、字典和列表描述舰队。"""
from teaching.lessons.day02 import solution
from teaching.lessons.day02.scene import show
from teaching.lesson import run


def make_fleet():
    # TODO A: 修改表示坐标的元组。
    position = (2, 3)
    # TODO B: 把巡洋舰的 vertical 设为 True。
    cruiser = {'position': position, 'length': 3, 'vertical': False}
    # TODO C: 向舰队列表添加侦察舰记录。
    fleet = [cruiser]
    return fleet


if __name__ == '__main__':
    run(show, make_fleet, solution.make_fleet)
