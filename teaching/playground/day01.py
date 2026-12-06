"""Day 1 · Store a position and change it with the arrow keys."""
from teaching.lessons.day01.solution import ShipSprite
from teaching.lesson import run
from teaching.lessons.day01.scene import show


class PracticeShip(ShipSprite):
    def __init__(self):
        # TODO A: Change the starting position.
        x, y = 200, 180
        # TODO B: Change the dimensions.
        super().__init__(x, y, width=60, height=120)

    def rotate(self):
        # TODO C: Update the angle on this ship.
        raise NotImplementedError('TODO C: self.angle += 90')


if __name__ == '__main__':
    run(show, PracticeShip, ShipSprite)
