"""Day 2 · Move from a coordinate to a record and then a fleet."""
from teaching.lessons.day02 import solution
from teaching.lessons.day02.scene import show
from teaching.lesson import run


def make_fleet():
    # TODO A: Change this coordinate tuple.
    position = (2, 3)
    # TODO B: Change the dictionary so the Cruiser is vertical.
    cruiser = {'position': position, 'length': 3, 'vertical': False}
    # TODO C: Create a Scout record and add it to this list.
    fleet = [cruiser]
    return fleet


if __name__ == '__main__':
    run(show, make_fleet, solution.make_fleet)
