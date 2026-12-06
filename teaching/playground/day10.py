"""第 10 课 · 重现计数错误，并验证修复结果。"""
from teaching.lessons.day10.solution import RepeatShotTest, ShotCounter
from teaching.lesson import run
from teaching.lessons.day10.scene import show


class PracticeCounter(ShotCounter):
    def fire(self, x, y):
        # TODO B: 在棋盘接受射击后再增加计数。
        self.count += 1
        return self.board.receive_shot(x, y)


class PracticeTest(RepeatShotTest):
    counter_type = PracticeCounter

    def test_count(self):
        raise NotImplementedError('TODO A: 断言只有一次射击被计入。')


if __name__ == '__main__':
    run(show, PracticeTest, RepeatShotTest)
