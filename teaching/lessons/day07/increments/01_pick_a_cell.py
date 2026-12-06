"""Let the computer choose from a short list."""
import random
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
        lab.shots([(*target, {'kind': 'sunk'})])
        lab.panel('Choose one candidate', f'Choices: {choices}', f'Computer picked {target}')

    Lab('Pick a target', 'Press Space a few times. Every pick comes from the list.').run(draw, key=pick)


if __name__ == '__main__':
    main()
