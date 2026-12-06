"""Day 9 · Give the same orders to a local or remote session."""
from teaching.lessons.day09 import solution
from teaching.lessons.day09.scene import configure, show
from teaching.lesson import run


def lock_fleet(session, fleet):
    # TODO A: Ask the given session to ready this fleet.
    raise NotImplementedError('TODO A: Submit the fleet through the session.')


def fire(session, x, y):
    # TODO B: Ask the given session to attack the target.
    raise NotImplementedError('TODO B: Submit the target through the session.')


if __name__ == '__main__':
    run(show, (lock_fleet, fire), (solution.lock_fleet, solution.fire), configure=configure)
