"""Let the computer choose from a short list."""
import random


# Teacher supplied. Locate the shared course code when running this file directly.
if not __package__:
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[4]))

from teaching.lab import Lab


def main():
    rng = random.Random(7)
    # EDIT A — Replace (4, 4) with (8, 2) in the list.
    choices = [(0, 0), (2, 3), (4, 4)]
    target = rng.choice(choices)

    def pick(key):
        nonlocal target
        if key == 'space':
            target = rng.choice(choices)

    def draw(lab):
        for cell in choices:
            lab.outline(*cell)
        lab.shots({f'{target[0]},{target[1]}': {'kind': 'sunk'}})
        lab.panel('Choose one candidate', f'Choices: {choices}', f'Computer picked {target}')

    Lab('Pick a target', 'Press Space a few times. Every pick comes from the list.').run(draw, key=pick)


if __name__ == '__main__':
    main()
