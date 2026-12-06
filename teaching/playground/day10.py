"""第 10 课 · 重现计数错误，并验证修复结果。"""
from teaching.lessons.day10 import solution
from teaching.lessons.day10.scene import ShotCounter, show
from teaching.lesson import run


class PracticeCounter(ShotCounter):
    def fire(self, x, y):
        # TODO B: 把计数更新放在 receive_shot 成功返回之后。
        self.count += 1
        return self.board.receive_shot(x, y)


def check_count(actual):
    # TODO A: 先写断言，检查一次有效射击后计数是否为一。
    raise NotImplementedError('TODO A: 先写断言，检查一次有效射击后计数是否为一。')


if __name__ == '__main__':
    run(show, (PracticeCounter, check_count), (ShotCounter, solution.check_count))
