"""Filter tried cells out of the computer's candidate list."""
import random


# Teacher supplied. Locate the shared course code when running this file directly.
if not __package__:
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[4]))

import random
from teaching.lab import Lab

# READ — The game definitions used by this checkpoint are included here.
SIZE = 10


class ComputerOpponent:
    def __init__(self, rng=None):
        self.rng = random if rng is None else rng

    def choose_target(self, tried):
        choices = []
        for y in range(SIZE):
            for x in range(SIZE):
                cell = (x, y)
                if cell not in tried:
                    choices.append(cell)
        return self.rng.choice(choices)


def main():
    cpu = ComputerOpponent(random.Random(7))
    # EDIT B — Change (0, 0) to (9, 9) and find the new water marker.
    tried = {(0, 0)}
    last = None

    def pick(key):
        nonlocal last
        if key == 'space' and len(tried) < SIZE * SIZE:
            last = cpu.choose_target(tried)
            tried.add(last)

    def draw(lab):
        lab.shots({f'{x},{y}': {'kind': 'miss'} for x, y in tried})
        if last is not None:
            lab.outline(*last)
        lab.panel('Search the grid for untried cells', f'Tried: {len(tried)}',
                  f'Last pick: {last}', f'Candidates remaining: {SIZE * SIZE - len(tried)}')

    Lab('Cross off tried cells', 'Press Space repeatedly and watch the remaining count.').run(draw, key=pick)


if __name__ == '__main__':
    main()
