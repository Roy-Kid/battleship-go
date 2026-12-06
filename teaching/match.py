"""The same Match decides turns and wins for both play modes."""
from teaching.board import Board


class Player:
    def __init__(self, name):
        self.name = name
        self.board = None
        self.wins = 0

    @property
    def ready(self):
        return self.board is not None

    def summary(self, target, won):
        stats = target.board.statistics() if target and target.ready else Board().statistics()
        if won:
            stats['score'] += 100
        return {'name': self.name, 'ready': self.ready, 'wins': self.wins, **stats}


class Match:
    def __init__(self):
        self._players = {}
        self.phase = 'lobby'
        self.turn = None
        self.winner = None
        self.round = 1
        self._log = []
        self._votes = set()

    @property
    def names(self):
        return tuple(player.name for player in self._players.values())

    def join(self, identity, name):
        if len(self._players) >= 2 or self.phase != 'lobby' or identity in self._players:
            raise ValueError('Room is full. Wait for both players to leave.')
        if not isinstance(name, str) or not name.strip() or len(name) > 16:
            raise ValueError('Name must contain 1 to 16 characters.')
        if any(player.name == name for player in self._players.values()):
            raise ValueError('This name is already in use.')
        self._players[identity] = Player(name)
        if len(self._players) == 2:
            self.phase = 'placement'

    def ready(self, identity, fleet):
        player = self._players.get(identity)
        if player is None or self.phase != 'placement' or player.ready:
            raise ValueError('Fleet is already locked or placement is unavailable.')
        board = Board()
        seen = set()
        for ship in fleet:
            if ship.name in seen or not board.place(ship):
                raise ValueError('Duplicate, overlapping or out-of-bounds ship.')
            seen.add(ship.name)
        if not board.complete:
            raise ValueError('Place all three ships first.')
        player.board = board
        if all(player.ready for player in self._players.values()):
            self.phase = 'battle'
            self.turn = list(self._players)[(self.round - 1) % 2]
            self._log = ['Battle started.']

    def attack(self, identity, x, y):
        if self.phase != 'battle' or self.turn != identity:
            raise ValueError('Wait for your turn.')
        enemy_id = self.next_player(identity)
        target = self._players[enemy_id].board
        result = target.receive_shot(x, y)
        name = self._players[identity].name
        self._log.append(f"{name}: {chr(65 + x)}{y + 1} — {result['kind']}")
        self._log = self._log[-4:]
        if target.defeated:
            self.phase, self.winner, self.turn = 'finished', identity, None
            self._players[identity].wins += 1
        else:
            self.turn = enemy_id
        return result

    def previous_targets(self, identity):
        enemy = self._players.get(self.next_player(identity))
        return enemy.board.targeted_cells if enemy and enemy.ready else set()

    def rematch(self, identity):
        if identity not in self._players or self.phase != 'finished':
            raise ValueError('Finish the current battle first.')
        self._votes.add(identity)
        if len(self._votes) == 2:
            for player in self._players.values():
                player.board = None
            self.round += 1
            self.phase, self.winner, self.turn = 'placement', None, None
            self._votes.clear()
            self._log = []

    def leave(self, identity):
        if identity in self._players:
            del self._players[identity]
            self.phase, self.turn = 'disconnected', None

    def view(self, identity):
        me = self._players[identity]
        enemy_id = self.next_player(identity)
        enemy = self._players.get(enemy_id)
        won = self.winner == identity
        return {
            'phase': self.phase,
            'round': self.round,
            'my_turn': self.turn == identity,
            'won': won,
            'me': me.summary(enemy, won),
            'enemy': enemy.summary(me, self.winner == enemy_id) if enemy else None,
            'fleet': me.board.ships if me.ready else (),
            'shots': enemy.board.shot_report() if enemy and enemy.ready else [],
            'incoming': me.board.shot_report() if me.ready else [],
            'log': self._log.copy(),
            'rematch_votes': len(self._votes),
            'voted_rematch': identity in self._votes,
        }

    @property
    def player_ids(self):
        return tuple(self._players)

    def next_player(self, identity):
        for other in self.player_ids:
            if other != identity:
                return other
        return None
