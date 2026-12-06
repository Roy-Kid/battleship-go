from unittest import TestCase

from teaching.board import Board


class ShotCounter:
    def __init__(self):
        self.board = Board()
        self.count = 0

    def fire(self, x, y):
        result = self.board.receive_shot(x, y)
        self.count += 1
        return result


class RepeatShotTest(TestCase):
    counter_type = ShotCounter

    def setUp(self):
        self.counter = self.counter_type()
        self.counter.fire(4, 5)
        with self.assertRaises(ValueError):
            self.counter.fire(4, 5)
        print(f'Count after one valid shot and one repeat: {self.counter.count}')

    def test_count(self):
        self.assertEqual(self.counter.count, 1)
