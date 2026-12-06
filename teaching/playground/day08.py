"""第 8 课 · 把目标坐标编码成 JSON 消息。"""
import json

from teaching.lessons.day08.solution import Shot
from teaching.lesson import run
from teaching.lessons.day08.scene import configure, show


class PracticeShot(Shot):
    def to_json(self):
        raise NotImplementedError('TODO A: 用 json.dumps 编码玩家、动作和坐标。')

    @classmethod
    def from_json(cls, signal):
        raise NotImplementedError('TODO B: 解析 JSON，再用 cls 创建射击对象。')


if __name__ == '__main__':
    run(show, PracticeShot, Shot, configure=configure)
