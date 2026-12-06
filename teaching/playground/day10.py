"""Day 10 · Reproduce a bug, then use an assertion to verify the fix."""
from teaching.lessons.day10 import solution
from teaching.lessons.day10.scene import ShotCounter, show
from teaching.lesson import run


class PracticeCounter(ShotCounter):
    def fire(self, x, y):
        # TODO B: Move the count update so rejected shots leave the count alone.
        self.count += 1
        return self.board.receive_shot(x, y)


def check_count(actual):
    # TODO A: Assert that exactly one valid shot was counted.
    raise NotImplementedError('TODO A: Assert that the count is one.')


if __name__ == '__main__':
    run(show, (PracticeCounter, check_count), (ShotCounter, solution.check_count))
