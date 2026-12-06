"""Day 1 · Store a position and change it with the arrow keys."""

from teaching.lessons.day01 import solution
from teaching.lessons.day01.scene import show
from teaching.lesson import run


def starting_values():
    x, y = 200, 180
    # TODO A: Change x and y. Predict which way the ship will move.
    width, height = 60, 120
    # TODO B: Change the width and height to draw a smaller ship.
    return x, y, width, height


def turn(angle):
    # TODO C: Return the old angle plus 90 degrees.
    raise NotImplementedError('TODO C: Return the angle after a quarter-turn.')


if __name__ == '__main__':
    run(show, (starting_values, turn), (solution.starting_values, solution.turn))
