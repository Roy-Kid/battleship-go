"""Day 7 · Give the computer an algorithm for choosing a fresh target."""
from teaching.board import SIZE
from teaching.lessons.day07.scene import show
from teaching.lesson import run
from teaching.opponent import ComputerOpponent


class PracticeOpponent(ComputerOpponent):
    def choose_target(self, tried):
        # TODO A: Loop over the SIZE × SIZE grid and keep cells absent from tried.
        # TODO B: Use self.rng.choice to select one candidate.
        raise NotImplementedError('TODO A: Choose one cell the computer has not tried.')


if __name__ == '__main__':
    run(show, PracticeOpponent, ComputerOpponent)
