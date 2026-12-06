"""Filter tried cells out of the computer's candidate list."""
import random
from teaching.lab import Lab
from teaching.board import SIZE
from teaching.opponent import ComputerOpponent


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
        lab.shots([(x, y, {'kind': 'miss'}) for x, y in tried])
        if last is not None:
            lab.outline(*last)
        lab.panel('Search the grid for untried cells', f'Tried: {len(tried)}',
                  f'Last pick: {last}', f'Candidates remaining: {SIZE * SIZE - len(tried)}')

    Lab('Cross off tried cells', 'Press Space repeatedly and watch the remaining count.').run(draw, key=pick)


if __name__ == '__main__':
    main()
