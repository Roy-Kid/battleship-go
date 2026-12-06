"""Day 10 · Reproduce a bug, then use an assertion to verify the fix."""
from teaching.lessons.day10.solution import RepeatShotTest, ShotCounter
from teaching.lesson import run
from teaching.lessons.day10.scene import show


class PracticeCounter(ShotCounter):
    def fire(self, x, y):
        # TODO B: Count the shot after the board accepts it.
        self.count += 1
        return self.board.receive_shot(x, y)


class PracticeTest(RepeatShotTest):
    counter_type = PracticeCounter

    def test_count(self):
        raise NotImplementedError('TODO A: Assert that only one shot counted.')


if __name__ == '__main__':
    run(show, PracticeTest, RepeatShotTest)
