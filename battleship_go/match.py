"""The server's authoritative state for one room."""
from battleship_go.board import Board


class Match:
    def __init__(self):
        self._names = {}
        self._boards = {}
        self.phase = 'lobby'
        self.turn = None
        self.winner = None
        self.round = 1

    @property
    def names(self):
        return tuple(self._names.values())

    def join(self, identity, name):
        if self.phase != 'lobby' or identity in self._names:
            raise ValueError('Room unavailable.')
        if not isinstance(name, str) or not name.strip() or len(name) > 16:
            raise ValueError('Use a name of 1 to 16 characters.')
        if name in self.names:
            raise ValueError('Name already in use.')
        self._names[identity] = name
        if len(self._names) == 2:
            self.phase = 'placement'

    def ready(self, identity, fleet):
        if identity not in self._names or self.phase != 'placement' or identity in self._boards:
            raise ValueError('Placement is unavailable.')
        board = Board()
        seen = set()
        for ship in fleet:
            if ship.name in seen or not board.place(ship):
                raise ValueError('Invalid fleet layout.')
            seen.add(ship.name)
        if not board.complete:
            raise ValueError('Place all five ships.')
        self._boards[identity] = board
        if len(self._boards) == 2:
            self.phase = 'battle'
            self.turn = next(iter(self._names))

    def attack(self, identity, x, y):
        if self.phase != 'battle' or self.turn != identity:
            raise ValueError('Wait for your turn.')
        enemy = self._opponent(identity)
        target = self._boards[enemy]
        result = target.receive_shot(x, y)
        if target.defeated:
            self.phase = 'finished'
            self.winner = identity
            self.turn = None
        else:
            self.turn = enemy
        return result

    def rematch(self, identity):
        if identity not in self._names or self.phase != 'finished':
            raise ValueError('Finish the current battle first.')
        self._boards.clear()
        self.phase = 'placement'
        self.winner = self.turn = None
        self.round += 1

    def leave(self, identity):
        self._names.pop(identity)
        self._boards.pop(identity, None)
        # A player can leave the lobby before a match is underway.
        if self.phase != 'lobby':
            self.phase = 'disconnected'
            self.turn = None

    def view(self, identity):
        own = self._boards.get(identity)
        enemy = self._boards.get(self._opponent(identity))
        return {
            'phase': self.phase, 'round': self.round,
            'my_turn': self.turn == identity,
            'winner': self._names.get(self.winner),
            'ready': own is not None,
            'fleet': own.ships if own else (),
            'incoming': own.shot_report() if own else [],
            'shots': enemy.shot_report() if enemy else [],
        }

    def _opponent(self, identity):
        return next((player for player in self._names if player != identity), None)
