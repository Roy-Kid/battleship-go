"""Day 3 · Give orders to two independent objects."""
from teaching.lessons.day03.scene import show
from teaching.lesson import run
from teaching import ship as solution


class Ship:
    def __init__(self, name, x, y, width, length, vertical=False):
        # TODO A: Store the six arguments on this instance.
        raise NotImplementedError('TODO A: Store the ship attributes on self.')

    def rotate(self):
        # TODO B: Toggle self.vertical.
        raise NotImplementedError('TODO B: Toggle the vertical attribute.')


class Cruiser(Ship):
    def __init__(self, x, y, vertical=False):
        # TODO C: Call super().__init__ to make a Cruiser 1 cell wide and 3 cells long.
        raise NotImplementedError('TODO C: Initialize a Cruiser through its parent class.')


if __name__ == '__main__':
    run(show, (Ship, Cruiser), (solution.Ship, solution.Cruiser))
