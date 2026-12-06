"""第 8 课 · 把目标坐标编码成 JSON 消息。"""
import json

from teaching.lessons.day08 import solution
from teaching.lessons.day08.scene import configure, show
from teaching.lesson import run


def pack_shot(name, x, y):
    # TODO A: 在 pack_shot 中编码射击字典，action 取 attack。
    raise NotImplementedError('TODO A: 在 pack_shot 中编码射击字典，action 取 attack。')


def read_shot(signal):
    # TODO B: 在 read_shot 中解码并返回 x 和 y。
    raise NotImplementedError('TODO B: 在 read_shot 中解码并返回 x 和 y。')


if __name__ == '__main__':
    run(show, (pack_shot, read_shot), (solution.pack_shot, solution.read_shot),
        configure=configure)
