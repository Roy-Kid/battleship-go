"""第 7 课 · 给电脑选一个尚未射击的目标。"""
from teaching.board import SIZE
from teaching.lessons.day07.scene import show
from teaching.lesson import run
from teaching.opponent import ComputerOpponent


class PracticeOpponent(ComputerOpponent):
    def choose_target(self, tried):
        # TODO A: 遍历整个棋盘，只收集不在 tried 里的坐标。
        # TODO B: 用 self.rng.choice 选择一个候选目标。
        raise NotImplementedError('TODO A: 遍历整个棋盘，只收集不在 tried 里的坐标。')


if __name__ == '__main__':
    run(show, PracticeOpponent, ComputerOpponent)
