"""Day 8 · Pack and read the coordinates of a shot."""
import json

from teaching.lessons.day08 import solution
from teaching.lessons.day08.scene import configure, show
from teaching.lesson import run


def pack_shot(name, x, y):
    # TODO A: Use json.dumps to encode a dictionary. Use action='attack'.
    raise NotImplementedError('TODO A: Encode a shot as JSON.')


def read_shot(signal):
    # TODO B: Use json.loads and return the x and y values as a tuple.
    raise NotImplementedError('TODO B: Read the coordinates from JSON.')


if __name__ == '__main__':
    run(show, (pack_shot, read_shot), (solution.pack_shot, solution.read_shot),
        configure=configure)
