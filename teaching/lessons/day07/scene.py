"""Run the student's target selection in a local game."""
import random

from teaching.game import Game
from teaching.session import LocalSession


def show(opponent_type, args):
    opponent = opponent_type(random.Random(7))
    tried = set()
    for _ in range(3):
        cell = opponent.choose_target(tried)
        print(f'Target: {cell}')
        if cell in tried:
            print('A target repeated. Check the candidate list.')
            return
        tried.add(cell)
    Game(LocalSession('Captain', opponent)).run(smoke=args.smoke)
