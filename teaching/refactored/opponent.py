"""Choose one untried cell without looking at the other fleet."""
import random

from teaching.refactored.board import SIZE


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
