"""Local implementation of the game screen's session interface."""
import time

from teaching.refactored.board import Board
from teaching.refactored.match import Match
from teaching.refactored.opponent import ComputerOpponent


class LocalSession:
    def __init__(self, name, opponent=None, *, delay=0.55):
        self.match = Match()
        self.match.join('you', name)
        self.match.join('cpu', 'Computer' if name != 'Computer' else 'Practice opponent')
        self.match.ready('cpu', Board.random_fleet().fleet_records())
        self.opponent = ComputerOpponent() if opponent is None else opponent
        self.delay = delay
        self.error = ''
        self.fatal = False
        self.pending = set()
        self.due = None

    @property
    def state(self):
        return self.match.view('you')

    def ready(self, fleet):
        return self._apply(self.match.ready, 'you', fleet)

    def attack(self, x, y):
        return self._apply(self.match.attack, 'you', x, y)

    def rematch(self):
        if self._apply(self.match.rematch, 'you'):
            self.match.rematch('cpu')
            self.match.ready('cpu', Board.random_fleet().fleet_records())
            return True
        return False

    def _apply(self, action, *args):
        try:
            action(*args)
        except ValueError as error:
            self.error = str(error)
            return False
        self.error = ''
        return True

    def tick(self):
        if self.match.phase != 'battle' or self.match.turn != 'cpu':
            self.due = None
            return
        now = time.monotonic()
        if self.due is None:
            self.due = now + self.delay
        if now >= self.due:
            target = self.opponent.choose_target(self.match.previous_targets('cpu'))
            self.match.attack('cpu', *target)
            self.due = None

    def close(self):
        pass
