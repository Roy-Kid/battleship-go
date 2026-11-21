"""The same Match decides turns and wins for both play modes."""
from teaching.refactored.board import Board
from teaching.refactored.ship import LENGTHS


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
        self.players = {}
        self.phase = 'lobby'
        self.turn = None
        self.winner = None
        self.round = 1
        self.log = []
        self.votes = set()

    def join(self, identity, name):
        if len(self.players) >= 2 or self.phase != 'lobby' or identity in self.players:
            raise ValueError('Room is full. Wait for both players to leave.')
        if not isinstance(name, str) or not name.strip() or len(name) > 16:
            raise ValueError('Name must contain 1 to 16 characters.')
        if any(player.name == name for player in self.players.values()):
            raise ValueError('This name is already in use.')
        self.players[identity] = Player(name)
        if len(self.players) == 2:
            self.phase = 'placement'

    def ready(self, identity, fleet):
        player = self.players[identity]
        if self.phase != 'placement' or player.ready:
            raise ValueError('Fleet is already locked or placement is unavailable.')
        player.board = Board.from_fleet(fleet)
        if all(player.ready for player in self.players.values()):
            self.phase = 'battle'
            self.turn = list(self.players)[(self.round - 1) % 2]
            self.log = ['Battle started.']

    def attack(self, identity, x, y):
        if self.phase != 'battle' or self.turn != identity:
            raise ValueError('Wait for your turn.')
        enemy_id = self._opponent(identity)
        target = self.players[enemy_id].board
        result = target.receive_shot(x, y)
        name = self.players[identity].name
        self.log.append(f"{name}: {chr(65 + x)}{y + 1} — {result['kind']}")
        self.log = self.log[-4:]
        if target.statistics()['sunk'] == len(LENGTHS):
            self.phase, self.winner, self.turn = 'finished', identity, None
            self.players[identity].wins += 1
        else:
            self.turn = enemy_id
        return result

    def previous_targets(self, identity):
        enemy = self.players.get(self._opponent(identity))
        return enemy.board.targeted_cells if enemy and enemy.ready else set()

    def rematch(self, identity):
        if self.phase != 'finished':
            raise ValueError('Finish the current battle first.')
        self.votes.add(identity)
        if len(self.votes) == 2:
            for player in self.players.values():
                player.board = None
            self.round += 1
            self.phase, self.winner, self.turn = 'placement', None, None
            self.votes.clear()
            self.log = []

    def leave(self, identity):
        if identity in self.players:
            del self.players[identity]
            self.phase, self.turn = 'disconnected', None

    def view(self, identity):
        me = self.players[identity]
        enemy_id = self._opponent(identity)
        enemy = self.players.get(enemy_id)
        won = self.winner == identity
        return {
            'phase': self.phase,
            'round': self.round,
            'my_turn': self.turn == identity,
            'won': won,
            'me': me.summary(enemy, won),
            'enemy': enemy.summary(me, self.winner == enemy_id) if enemy else None,
            'fleet': me.board.fleet_records() if me.ready else [],
            'shots': enemy.board.shot_report() if enemy and enemy.ready else {},
            'incoming': me.board.shot_report() if me.ready else {},
            'log': self.log.copy(),
            'rematch_votes': len(self.votes),
            'voted_rematch': identity in self.votes,
        }

    def _opponent(self, identity):
        return next((other for other in self.players if other != identity), None)
